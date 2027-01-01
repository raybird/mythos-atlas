#!/usr/bin/env python3
"""無人值守排程的固定動作：開分支、選頁、檢查後提交、收尾。

Usage（在主目錄執行）:
  python3 scripts/auto_branch.py start  enrich|analysis
  python3 scripts/auto_branch.py submit enrich|analysis
  python3 scripts/auto_branch.py finish enrich|analysis

工作區 = 主目錄往上兩層（/workspace/projects/mythos-atlas → /workspace），測試用 MYTHOS_WORKSPACE 覆寫。
只推 auto/ 分支，不碰 master。規則見 docs/content-quality/scheduler-prompts.md。
"""

import datetime
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SPACE = Path(os.environ.get('MYTHOS_WORKSPACE') or ROOT.parent.parent)
TREES = SPACE / 'worktrees'
PROGRESS = SPACE / '.wukong' / 'progress'
RECORDS = PROGRESS / 'mythos-enrich'
MAX_PENDING = 3       # 等待審閱的分支達此數就不再產出
MAX_ATTEMPTS = 2      # 同一頁沒有結論時最多試幾次
MAX_MINUTES = 50      # Wukong 在 60 分鐘強制中止回合，留時間收尾
MIN_SOURCES = 2
MIN_CHECKS = 5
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
        print('上一輪沒有收尾，先收尾：')
        try:
            finish(kind)
        except Stop as e:
            print(e)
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
    print(f'OK\n分支：{branch}\n工作目錄：{tree}')
    if page:
        print(f'頁面：{tree / page}\n頁面代號（紀錄的 file 欄）：{page}\n紀錄檔：{state["record"]}')
        triage = json.loads((tree / 'docs/content-quality/triage.json').read_text(encoding='utf-8'))
        points = [p for e in triage if e['file'] == page for p in e['points']]
        print('初篩線索：' + ('；'.join(points) or '無，整頁照查'))
    else:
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
    for i, c in enumerate(checks, 1):
        if c.get('ok') is not True or not str(c.get('claim', '')).strip() or not str(c.get('quote', '')).strip() \
                or not re.match(r'https?://', str(c.get('url', ''))):
            bad.append(f'checks 第 {i} 項不符，或缺 claim／url／quote')
    if len(checks) < MIN_CHECKS:
        bad.append(f'checks 至少要 {MIN_CHECKS} 項')
    if len({str(c.get('url')) for c in checks}) < MIN_SOURCES:
        bad.append(f'checks 要有至少 {MIN_SOURCES} 個開到內文的網址')
    if bad:
        raise Stop('擋下：' + '；'.join(bad))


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
    minutes = (time.time() - state['started']) / 60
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
    print('OK 已收尾：' + (f'{branch} 已推送，等待審閱' if pushed else
                       f'{branch} 已提交但推不上去，保留在本機：{error}' if commit else '沒有提交，分支已刪除'))


def remote_sha(branch):
    return (git('ls-remote', '--heads', 'origin', f'refs/heads/{branch}', check=False).split() or [''])[0]


def main(argv):
    if len(argv) != 2 or argv[0] not in ('start', 'submit', 'finish') or argv[1] not in ('enrich', 'analysis'):
        print(__doc__)
        return 2
    try:
        {'start': start, 'submit': submit, 'finish': finish}[argv[0]](argv[1])
    except Stop as e:
        print(e)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
