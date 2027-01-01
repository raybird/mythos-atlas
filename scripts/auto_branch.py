#!/usr/bin/env python3
"""無人值守排程的固定動作：開分支、選頁、檢查後提交、收尾。

Usage（在主目錄執行）:
  python3 scripts/auto_branch.py start  enrich|analysis
  python3 scripts/auto_branch.py check  enrich             只核對查證紀錄，不提交
  python3 scripts/auto_branch.py submit enrich|analysis
  python3 scripts/auto_branch.py finish enrich|analysis

工作區 = 主目錄往上兩層（/workspace/projects/mythos-atlas → /workspace），測試用 MYTHOS_WORKSPACE 覆寫。
只推 auto/ 分支，不碰 master。規則見 docs/content-quality/scheduler-prompts.md。
"""

import datetime
import fcntl
import html
import http.client
import json
import os
import re
import subprocess
import sys
import time
import unicodedata
import urllib.parse
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from page_meta import REF_HEADING, split_frontmatter

ROOT = Path(__file__).resolve().parent.parent
SPACE = Path(os.environ.get('MYTHOS_WORKSPACE') or ROOT.parent.parent)
TREES = SPACE / 'worktrees'
PROGRESS = SPACE / '.wukong' / 'progress'
RECORDS = PROGRESS / 'mythos-enrich'
MAX_PENDING = 3       # 等待審閱的分支達此數就不再產出
MAX_ATTEMPTS = 2      # 同一頁沒有結論時最多試幾次
MAX_MINUTES = 50      # Wukong 在 60 分鐘強制中止回合，留時間收尾
ROUND_MINUTES = 60    # 一個回合最長多久；同一回合內重複 start 不換頁
MIN_SOURCES = 2
MIN_CHECKS = 5
MAX_SENTENCES = 3     # 一項查證最多涵蓋幾句，避免整段貼上充數
MAX_NOTES = 3         # 不需要來源的說明句上限，一項一句
# 搜尋結果頁會回顯查詢字，本庫的舊頁也不能當自己的來源
NOT_SOURCE = re.compile(r'[?&](q|query|search|s)=|raybird/mythos-atlas', re.I)
MIN_ADDED = 300       # 加深既有文章至少新增的中文字數
# build_indexes 會改寫的檔案；執行者自己先跑過也沒關係，submit 一律還原後重產
GENERATED = re.compile(r'(?:.+/)?README\.md|analysis-index\.md|metadata\.json|stats/verification\.md')
VERDICTS = ('fixed', 'withdraw', 'failed', 'unchecked')


class Stop(Exception):
    """正常停止或擋下；訊息印給執行者看。"""


def git(*args, cwd=ROOT, check=True):
    p = subprocess.run(['git', '-c', 'core.quotepath=false', *args], cwd=cwd, text=True,
                       stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if check and p.returncode:
        raise Stop(f'git {" ".join(args)} 失敗：\n{(p.stderr or p.stdout).strip()}')
    return p.stdout


def lines(path):
    return path.read_text(encoding='utf-8').splitlines() if path.exists() else []


def state_path(kind):
    return TREES / f'{kind}.json'


def load_state(kind):
    try:
        return json.loads(state_path(kind).read_text(encoding='utf-8'))
    except FileNotFoundError:
        raise Stop('沒有進行中的工作，先執行 start')
    except ValueError:
        state_path(kind).unlink()
        raise Stop('進行中的狀態檔壞掉，已清除；留下的工作目錄與分支由人處理')


def save_state(kind, state):
    tmp = state_path(kind).with_suffix('.tmp')
    tmp.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding='utf-8')
    os.replace(tmp, state_path(kind))


def pending_branches():
    out = git('for-each-ref', '--format=%(refname:short)', '--no-merged', 'origin/master', 'refs/remotes/origin/auto/')
    return out.split()


def pending_files(branches):
    return {f for b in branches for f in git('diff', '--name-only', f'origin/master...{b}').splitlines()}


def pick_page(skip):
    out = git('grep', '-l', '^verification: suspect', 'origin/master', '--', 'cultures', 'themes', check=False)
    attempted = lines(RECORDS / 'attempted.txt')
    done = set(lines(RECORDS / 'done.txt'))
    for page in (x.split(':', 1)[1] for x in out.splitlines()):
        if page not in done and page not in skip and attempted.count(page) < MAX_ATTEMPTS:
            return page
    raise Stop('STOP 沒有待查的可疑頁')


def start(kind):
    TREES.mkdir(parents=True, exist_ok=True)
    RECORDS.mkdir(parents=True, exist_ok=True)
    if state_path(kind).exists():
        try:
            state = load_state(kind)
        except Stop as e:
            print(e)
            state = None
        if state and minutes_since(state['started']) < ROUND_MINUTES and Path(state['worktree']).is_dir():
            print('OK 這一輪已經開始過，沿用同一份工作，不必再執行 start')
            return show(kind, state)
    ended = TREES / f'{kind}.ended'
    if state_path(kind).exists():
        print('上一輪沒有收尾，先收尾：')
        try:
            finish(kind)
        except Stop as e:
            print(e)
        ended.unlink(missing_ok=True)       # 收的是上一輪，不算這一輪結束
    if ended.exists() and minutes_since(ended.stat().st_mtime) < ROUND_MINUTES:
        raise Stop(f'STOP 這一輪已經收尾，不再開始（人要提早重跑就刪掉 {ended}）')
    git('fetch', '--prune', 'origin')
    waiting = pending_branches()
    if len(waiting) >= MAX_PENDING:
        raise Stop('STOP 等待人工審閱：' + '、'.join(waiting))
    busy = pending_files(waiting)
    page = pick_page(busy) if kind == 'enrich' else None
    branch = f'auto/{kind}-{datetime.datetime.now():%Y%m%d-%H%M%S}'
    while git('branch', '--list', branch).strip():
        time.sleep(1)
        branch = f'auto/{kind}-{datetime.datetime.now():%Y%m%d-%H%M%S}'
    tree = TREES / branch.split('/')[1]
    git('worktree', 'add', '--no-track', '-b', branch, str(tree), 'origin/master')
    state = {'branch': branch, 'worktree': str(tree), 'started': time.time(), 'page': page,
             'base': git('rev-parse', branch).strip()}
    if page:
        state['record'] = str(RECORDS / f'{tree.name}.json')
        with open(RECORDS / 'attempted.txt', 'a', encoding='utf-8') as f:
            f.write(page + '\n')
    save_state(kind, state)
    print('OK')
    show(kind, state, busy)


def minutes_since(moment):
    return (time.time() - moment) / 60


def show(kind, state, busy=None):
    tree, page = Path(state['worktree']), state.get('page')
    print(f'分支：{state["branch"]}\n工作目錄：{tree}')
    if page:
        print(f'頁面：{tree / page}\n頁面代號（紀錄的 file 欄）：{page}\n紀錄檔：{state["record"]}')
        triage = json.loads((tree / 'docs/content-quality/triage.json').read_text(encoding='utf-8'))
        points = [p for e in triage if e['file'] == page for p in e['points']]
        print('初篩線索：' + ('；'.join(points) or '無，整頁照查'))
    else:
        if busy is None:
            busy = pending_files(pending_branches())
        taken = sorted(f for f in busy if f.startswith('analyses/') and not f.endswith('README.md'))
        print('待審中、要避開的文章：' + ('、'.join(taken) or '無'))


def check_record(state):
    """fixed 頁要有查證者的逐項清單才可提交。"""
    try:
        rec = json.loads(Path(state['record']).read_text(encoding='utf-8'))
    except (FileNotFoundError, ValueError) as e:
        raise Stop(f'擋下：紀錄檔讀不到或格式錯誤（{e}）')
    if not isinstance(rec, dict):
        raise Stop('擋下：紀錄檔要是一個 JSON 物件，不是清單')
    bad = []
    if rec.get('file') != state['page']:
        bad.append(f'file 應為 {state["page"]}')
    if rec.get('verdict') != 'fixed':
        bad.append('verdict 不是 fixed，不提交')
    checks = rec.get('checks')
    if not isinstance(checks, list) or not all(isinstance(c, dict) for c in checks):
        raise Stop('擋下：checks 要是清單，每一項是含 claim／url／quote／ok 的物件')
    for c in checks:      # null、數字、清單一律當成沒填
        for k in ('claim', 'url', 'quote', 'note'):
            c[k] = c[k].strip() if isinstance(c.get(k), str) else ''
    notes = [c for c in checks if c['note'] and not c['url'] and not c['quote']]
    sourced = [c for c in checks if c not in notes]
    for i, c in enumerate(checks, 1):
        if c.get('ok') is not True or not str(c.get('claim', '')).strip():
            bad.append(f'checks 第 {i} 項不符，或缺 claim')
        elif c in sourced and (not str(c.get('quote', '')).strip() or not re.match(r'https?://', str(c.get('url', '')))):
            bad.append(f'checks 第 {i} 項缺 url 或 quote')
        elif c in sourced and re.search(r'[A-Za-z0-9]{40}', c['quote']):
            bad.append(f'checks 第 {i} 項的原句沒有空格，要照網頁原樣複製，人才讀得懂')
        elif c in sourced and NOT_SOURCE.search(c['url']):
            bad.append(f'checks 第 {i} 項的網址是搜尋結果頁或本庫自己，要換成來源頁')
    if len(notes) > MAX_NOTES:
        bad.append(f'note 項最多 {MAX_NOTES} 項，其餘要有來源')
    if bad:
        raise Stop('擋下：' + '；'.join(bad))
    page = (Path(state['worktree']) / state['page']).read_text(encoding='utf-8')
    bad += check_coverage(page, checks)
    if any(sum(squash(s) in squash(c['claim']) for s in sentences(page)) > 1 for c in notes):
        bad.append('note 項一項只能有一句')
    check_sources(sourced)
    Path(state['record']).write_text(json.dumps(rec, ensure_ascii=False, indent=1), encoding='utf-8')
    for i, c in enumerate(checks, 1):
        if c.get('quote_found') is False:
            bad.append(f'checks 第 {i} 項的原句不在 {c["url"]}：「{c["quote"][:80]}」')
        elif c in sourced and c['quote_found'] is None:
            print(f'注意：腳本打不開 {c["url"]}，第 {i} 項由人核對')
    confirmed = [c for c in sourced if c['quote_found']]
    unread = [c for c in sourced if c['quote_found'] is None]
    if len(unread) * 3 > len(sourced):
        bad.append(f'腳本打不開的項目有 {len(unread)} 項，超過三分之一，要換來源')
    if len(confirmed) < MIN_CHECKS:
        bad.append(f'腳本核對得到原句的項目至少要 {MIN_CHECKS} 項，目前 {len(confirmed)}')
    if len({c['url'] for c in confirmed}) < MIN_SOURCES:
        bad.append(f'腳本核對得到原句的網址至少要 {MIN_SOURCES} 個')
    if bad:
        raise Stop('擋下：\n' + '\n'.join(bad))


def squash(text):
    """去掉標點、空白與大小寫差異，只比文字。"""
    text = re.sub(r'\]\((?:[^()\n]|\([^()\n]*\))*\)', ']', text.replace('\\', ''))      # Markdown 連結只留文字
    text = re.sub(r'\[\s*\d{1,3}\s*\]', '', text)      # 註腳編號
    return re.sub(r'[\W_]+', '', unicodedata.normalize('NFKC', text).lower())


def sentences(page):
    """正文要逐句查證的句子：不含 frontmatter、標題、書目與太短的片段。"""
    body = split_frontmatter(page)[1]
    out, skip = [], 0      # skip：書目標題的層級，底下的小標題也算書目
    for line in body.splitlines():
        if line.startswith('#'):
            level = len(line) - len(line.lstrip('#'))
            if REF_HEADING.match(line) or '延伸閱讀' in line:
                skip = level
            elif level <= skip:
                skip = 0
            continue
        if skip:
            continue
        out += [s.strip() for s in re.split(r'(?<=[。！？])|\|', line) if count_han(s) >= 8]
    return out


def fetch(url):
    """回傳 (網頁文字, 是否完整)；打不開或不是文字頁時文字為 None。"""
    try:
        safe = urllib.parse.quote(url, safe="%/:=&?~#+!$,;'@()*[]")
        req = urllib.request.Request(safe, headers={'User-Agent': 'quote-check/1.0'})
        raw, whole, limit = b'', False, time.monotonic() + 40
        with urllib.request.urlopen(req, timeout=20) as r:
            if r.status != 200 or not re.match(r'text/|application/xhtml', r.headers.get_content_type()):
                return None, False
            while len(raw) < 5_000_000 and time.monotonic() < limit:
                part = r.read1(65536)
                if not part:
                    whole = True
                    break
                raw += part
            meta = re.search(rb'<meta[^>]+charset=["\']?([\w-]+)', raw[:4096], re.I)
            charset = r.headers.get_content_charset() or (meta and meta.group(1).decode()) or 'utf-8'
        text = raw.decode(charset, 'replace')
    except (OSError, ValueError, LookupError, http.client.HTTPException):
        return None, False
    text = re.sub(r'<(script|style)\b.*?</\1\s*>', ' ', text, flags=re.S | re.I)
    return squash(html.unescape(re.sub(r'<[^>]+>', ' ', text))), whole


def weight(text):
    """中日韓一個字約抵三個字母。"""
    return sum(3 if c >= '\u2e80' else 1 for c in text)


def quote_found(quote, text):
    """省略號隔開的每一段都要夠長，而且都在網頁上。"""
    parts = [p for p in (squash(x) for x in re.split(r'\.(?:\s*\.){2,}|[…⋯]+', quote)) if p]
    if sum(map(weight, parts)) < 12 or any(weight(p) < 10 for p in parts):
        return False
    return all(p in text for p in parts)


def check_sources(checks):
    """自己打開網址比對原句，結果寫回各項的 quote_found：true／false／null（打不開或沒拿到完整內文）。"""
    urls = sorted({c['url'] for c in checks})
    with ThreadPoolExecutor(8) as pool:
        pages = dict(zip(urls, pool.map(fetch, urls)))
    for c in checks:
        text, whole = pages[c['url']]
        found = text is not None and quote_found(c['quote'], text)
        # 驗證頁、空白頁、只讀到一半的長頁：找不到不代表原句是編的
        c['quote_found'] = True if found else None if text is None or not whole or len(text) < 400 else False


def check_coverage(page, checks):
    """正文每一句都要原樣出現在某一項的 claim。"""
    wanted = sentences(page)
    claims = [squash(c['claim']) for c in checks]
    bad = [f'正文沒有對應的查證項目：「{s}」' for s in wanted if not any(squash(s) in c for c in claims)]
    for i, c in enumerate(claims, 1):
        if sum(squash(s) in c for s in wanted) > MAX_SENTENCES:
            bad.append(f'checks 第 {i} 項涵蓋超過 {MAX_SENTENCES} 句，要拆開')
    return bad


def check(kind):
    if kind != 'enrich':
        raise Stop('分析文章沒有查證紀錄，不需要 check')
    check_record(load_state(kind))
    print('OK 每一句都有查證項目，打得開的網頁都找得到原句')


def count_han(text):
    return len(re.findall(r'[\u4e00-\u9fff]', text))


def changed(tree):
    out = git('status', '--porcelain', '-z', '--untracked-files=all', '--no-renames', cwd=tree)
    return sorted(x[3:] for x in out.split('\0') if x)


def run(tree, *args):
    p = subprocess.run([sys.executable, *args], cwd=tree, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    if p.returncode:
        shown = [x for x in p.stdout.splitlines() if 'ERROR' in x] or p.stdout.splitlines()[-15:]
        raise Stop(f'擋下：{" ".join(args)} 沒有通過，修正後再執行 submit：\n' + '\n'.join(shown[:20]))


def submit(kind):
    state = load_state(kind)
    tree = Path(state['worktree'])
    minutes = minutes_since(state['started'])
    if minutes > MAX_MINUTES:
        raise Stop(f'擋下：已過 {minutes:.0f} 分鐘，不提交，執行 finish')
    done = state.get('commit')
    if git('rev-parse', 'HEAD', cwd=tree).strip() == done and not changed(tree):
        push(state)     # 上次已提交、只有推送失敗
        print(f'OK 已推送：{state["branch"]}')
        return
    # 執行者自己做的提交退回成未提交的修改，照樣檢查
    git('reset', '-q', '--mixed', done or state['base'], cwd=tree)
    tracked = set(git('ls-files', cwd=tree).splitlines())
    generated = [f for f in changed(tree) if f in tracked and GENERATED.fullmatch(f)]
    if generated:
        git('checkout', 'HEAD', '--', *generated, cwd=tree)
    mine = changed(tree)
    gone = [f for f in mine if not (tree / f).is_file()]
    if gone:
        raise Stop('擋下：不可刪除或改名檔案：' + '、'.join(gone))
    if kind == 'enrich':
        check_record(state)
        page = state['page']
        if mine != [page]:
            raise Stop(f'擋下：只能修改 {page}，目前是：' + ('、'.join(mine) or '沒有修改'))
        path = tree / page
        today = datetime.date.today().isoformat()
        text, n = re.subn(r'\A(---\n(?:.*\n)*?)verification: \w+\n(?:verified_on: .*\n)?',
                          rf'\g<1>verification: partial\nverified_on: {today}\n', path.read_text(encoding='utf-8'), count=1)
        if not n:
            raise Stop('擋下：frontmatter 沒有 verification 欄')
        path.write_text(text, encoding='utf-8')
        message = f'content: 查證 {page.removeprefix("cultures/").removesuffix(".md")}'
    else:
        if len(mine) != 1 or not re.fullmatch(r'analyses/[^/]+\.md', mine[0]) or mine[0].endswith('README.md'):
            raise Stop('擋下：一次只能新增或修改一篇 analyses/ 文章，目前是：' + ('、'.join(mine) or '沒有修改'))
        added = count_han((tree / mine[0]).read_text(encoding='utf-8')) \
            - count_han(git('show', f'{state["base"]}:{mine[0]}', cwd=tree, check=False))
        if mine[0] in tracked and added < MIN_ADDED:
            raise Stop(f'擋下：加深既有文章至少要新增 {MIN_ADDED} 個中文字，目前 {added}')
        message = f'analysis: {Path(mine[0]).stem}'
    run(tree, 'scripts/build_indexes.py', '--write')
    run(tree, 'scripts/ci_checks.py')
    git('add', '-A', cwd=tree)
    git('commit', '-q', '-m', message, cwd=tree)
    state['commit'] = git('rev-parse', 'HEAD', cwd=tree).strip()
    save_state(kind, state)
    push(state)
    print(f'OK 已提交並推送：{state["branch"]}（{message}）')


def push(state):
    git('push', '-q', 'origin', f'HEAD:refs/heads/{state["branch"]}', cwd=state['worktree'])


def finish(kind):
    state = load_state(kind)
    branch, tree, commit = state['branch'], Path(state['worktree']), state.get('commit')
    error = ''
    if commit and remote_sha(branch) != commit:
        try:
            git('push', '-q', 'origin', f'{commit}:refs/heads/{branch}')
        except Stop as e:
            error = str(e)
    pushed = bool(commit) and remote_sha(branch) == commit
    git('worktree', 'remove', '--force', str(tree), check=False)
    git('worktree', 'prune')
    if pushed or not commit:      # 遠端已有同一份，或沒有通過檢查的內容
        git('branch', '-D', branch, check=False)
    if state.get('page'):
        try:
            verdict = json.loads(Path(state['record']).read_text(encoding='utf-8')).get('verdict')
        except (FileNotFoundError, ValueError, AttributeError):
            verdict = None
        # fixed 但沒有提交（例如 CI 沒過）不算有結論，留待下一輪
        if verdict in ('withdraw', 'failed') or (verdict == 'fixed' and commit):
            with open(RECORDS / 'done.txt', 'a', encoding='utf-8') as f:
                f.write(state['page'] + '\n')
        print(f'已收尾的頁面：{state["page"]}\n判定：{verdict if verdict in VERDICTS else "沒有紀錄"}')
    state_path(kind).unlink()
    (TREES / f'{kind}.ended').touch()
    print('OK 已收尾：' + (f'{branch} 已推送，等待審閱' if pushed else
                       f'{branch} 已提交但推不上去，保留在本機：{error}' if commit else '沒有提交，分支已刪除'))


def remote_sha(branch):
    return (git('ls-remote', '--heads', 'origin', f'refs/heads/{branch}', check=False).split() or [''])[0]


def main(argv):
    if len(argv) != 2 or argv[0] not in ('start', 'check', 'submit', 'finish') or argv[1] not in ('enrich', 'analysis'):
        print(__doc__)
        return 2
    TREES.mkdir(parents=True, exist_ok=True)
    with open(TREES / f'{argv[1]}.lock', 'w') as lock:      # 兩個 subagent 同時執行時排隊
        fcntl.flock(lock, fcntl.LOCK_EX)
        return run_command(*argv)


def run_command(command, kind):
    try:
        {'start': start, 'check': check, 'submit': submit, 'finish': finish}[command](kind)
    except Stop as e:
        print(e)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
