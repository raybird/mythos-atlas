#!/usr/bin/env python3
"""auto_branch.py 的測試：臨時 repo 加本機 bare remote，索引與 CI 用替身。"""

import json
import os
import shutil
import subprocess
import sys
import tempfile
import threading
import unittest
from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path

HERE = Path(__file__).resolve().parent
A, B = 'cultures/x/gods/中文 頁.md', 'cultures/x/stories/b.md'
PAGE = '---\ntype: god\nverification: suspect\n---\n\n# 頁\n'


class Web(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == '/gone':
            return self.send_error(403)
        if self.path == '/blank':
            self.send_response(200)
            self.send_header('Content-Type', 'text/html')
            self.end_headers()
            return self.wfile.write(b'please verify')
        self.send_response(200)
        self.send_header('Content-Type', 'application/pdf' if self.path == '/pdf' else 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(('<p>The <i>snake</i> mother&#8217;s cord, called Toon.</p><script>hidden words here</script>' + ' filler' * 100).encode())

    def log_message(self, *args):
        pass


SERVER = HTTPServer(('127.0.0.1', 0), Web)
threading.Thread(target=SERVER.serve_forever, daemon=True).start()
WEB = f'http://127.0.0.1:{SERVER.server_port}'
QUOTE = "The snake mother's cord ... called Toon"


class AutoBranch(unittest.TestCase):
    def setUp(self):
        self.space = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.space)
        self.env = dict(os.environ, MYTHOS_WORKSPACE=str(self.space), GIT_CONFIG_GLOBAL=os.devnull,
                        **{f'GIT_{w}_{k}': v for w in ('AUTHOR', 'COMMITTER') for k, v in (('NAME', 't'), ('EMAIL', 't@t'))})
        self.main = self.space / 'projects' / 'm'
        self.remote = self.space / 'remote.git'
        self.git('init', '-q', '--bare', str(self.remote), cwd=self.space)
        self.git('init', '-q', '-b', 'master', str(self.main), cwd=self.space)
        for rel, text in {
            '.gitignore': '__pycache__/\n', A: PAGE, B: PAGE, 'analyses/old.md': 'old\n', 'analyses/README.md': 'r\n', 'metadata.json': '0\n',
            'docs/content-quality/triage.json': json.dumps([{'file': A, 'points': ['線索甲']}]),
            'scripts/build_indexes.py': "open('metadata.json', 'a').write('1\\n')\n",
            'scripts/ci_checks.py': "import os, sys\nif os.path.exists('BAD') or 'BAD' in open('analyses/old.md').read():\n"
                                    "    print('[ERROR] 壞'); sys.exit(1)\n",
        }.items():
            f = self.main / rel
            f.parent.mkdir(parents=True, exist_ok=True)
            f.write_text(text, encoding='utf-8')
        for f in ('auto_branch.py', 'page_meta.py'):
            shutil.copy(HERE / f, self.main / 'scripts')
        self.git('add', '-A')
        self.git('commit', '-qm', 'init')
        self.git('remote', 'add', 'origin', str(self.remote))
        self.git('push', '-q', 'origin', 'master')
        self.base = self.git('rev-parse', 'HEAD')

    def git(self, *args, cwd=None):
        return subprocess.run(['git', '-c', 'core.quotepath=false', *args], cwd=cwd or self.main, env=self.env,
                              text=True, check=True, stdout=subprocess.PIPE).stdout.strip()

    def call(self, *args, code=0):
        p = subprocess.run([sys.executable, 'scripts/auto_branch.py', *args], cwd=self.main, env=self.env, text=True,
                           stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
        self.assertEqual(p.returncode, code, p.stdout)
        return p.stdout

    def next_round(self, kind='enrich'):
        """把時間往前推到下一個回合。"""
        trees = self.space / 'worktrees'
        (trees / f'{kind}.ended').unlink(missing_ok=True)
        try:
            state = self.state(kind)
        except (FileNotFoundError, ValueError):
            return
        (trees / f'{kind}.json').write_text(json.dumps({**state, 'started': state['started'] - 7200}), encoding='utf-8')

    def state(self, kind='enrich'):
        return json.loads((self.space / 'worktrees' / f'{kind}.json').read_text(encoding='utf-8'))

    def record(self, **over):
        s = self.state()
        checks = [{'claim': 'c', 'url': f'{WEB}/{i}', 'quote': QUOTE, 'ok': True} for i in (1, 2, 1, 2, 1)]
        Path(s['record']).write_text(json.dumps({'file': s['page'], 'verdict': 'fixed', 'checks': checks, **over}), encoding='utf-8')
        return s

    def edit(self, rel, text='改\n', kind='enrich'):
        with open(Path(self.state(kind)['worktree']) / rel, 'a', encoding='utf-8') as f:
            f.write(text)

    def remote_master_unchanged(self):
        self.assertEqual(self.git('ls-remote', 'origin', 'master').split()[0], self.base)
        self.assertEqual(self.git('rev-parse', 'HEAD'), self.base)
        self.assertEqual(self.git('status', '--porcelain'), '')

    def test_enrich_pushes_only_auto_branch(self):
        self.assertIn('線索甲', self.call('start', 'enrich'))
        s = self.record()
        self.edit(A)
        self.call('submit', 'enrich')
        self.assertIn('等待審閱', self.call('finish', 'enrich'))
        self.assertEqual(self.git('branch', '--list', 'auto/*'), '')    # 遠端已有，本機不留
        self.git('fetch', '-q', 'origin')
        files = self.git('diff', '--name-only', f'origin/master...origin/{s["branch"]}').splitlines()
        self.assertEqual(sorted(files), sorted([A, 'metadata.json']))
        self.assertIn('verification: partial\nverified_on: 2', self.git('show', f'origin/{s["branch"]}:{A}'))
        self.assertFalse(Path(s['worktree']).exists())
        self.remote_master_unchanged()
        self.next_round('enrich')
        self.call('start', 'enrich')
        self.assertEqual(self.state()['page'], B)       # 待審的頁不再選

    def test_submit_blocked_without_checked_record(self):
        self.call('start', 'enrich')
        self.edit(A)
        self.call('submit', 'enrich', code=1)           # 沒有紀錄檔
        one = {'claim': 'c', 'url': f'{WEB}/1', 'quote': QUOTE, 'ok': True}
        two = {**one, 'url': f'{WEB}/2'}
        for over in ({'checks': []}, {'checks': [one, two]}, {'checks': [one] * 5}, {'verdict': 'withdraw'}, {'file': B},
                     {'checks': [one] * 4 + [{**two, 'quote': ''}]}, {'checks': [one] * 4 + [{**two, 'ok': False}]}):
            self.record(**over)
            self.assertIn('擋下', self.call('submit', 'enrich', code=1))
        self.record()
        self.edit(B)
        self.assertIn('只能修改', self.call('submit', 'enrich', code=1))
        self.assertEqual(self.git('ls-remote', '--heads', 'origin', 'auto/*'), '')

    def test_quotes_are_looked_up_on_the_page(self):
        self.call('start', 'enrich')
        s = self.record()
        self.edit(A)
        good = json.loads(Path(s['record']).read_text(encoding='utf-8'))['checks']
        for over, said in (({'quote': 'The snake swallowed the sisters'}, '第 6 項的原句不在'),
                           ({'quote': 'hidden words here'}, '第 6 項的原句不在'),
                           ({'quote': '...'}, '第 6 項的原句不在')):
            self.record(checks=good + [{**good[0], **over}])
            self.assertIn(said, self.call('submit', 'enrich', code=1))
        self.record(checks=good[:4] + [{**good[0], 'url': f'{WEB}/gone'}])      # 打不開的不算數
        self.assertIn('至少要 5 項，目前 4', self.call('check', 'enrich', code=1))
        self.record(checks=good + [{**good[0], 'url': f'{WEB}/{x}'} for x in ('gone', 'pdf')])
        self.assertEqual(self.call('check', 'enrich').count('由人核對'), 2)
        found = [c['quote_found'] for c in json.loads(Path(s['record']).read_text(encoding='utf-8'))['checks']]
        self.assertEqual(found, [True] * 5 + [None] * 2)
        self.assertEqual(self.git('ls-remote', '--heads', 'origin', 'auto/*'), '')      # check 不提交

    def test_every_sentence_needs_a_check(self):
        self.call('start', 'enrich')
        s = self.record()
        good = json.loads(Path(s['record']).read_text(encoding='utf-8'))['checks']
        one, two = '母蛇握著名叫筋繩的繩索。', '大地原本是一片荒漠沒有生命。'
        self.edit(A, f'\n{one}**{two}**\n\n## 參考文獻\n\n- 這一行是書目所以不必逐句查證\n')
        out = self.call('check', 'enrich', code=1)
        self.assertIn(two.rstrip('。'), out)
        self.assertNotIn('書目所以', out)
        self.record(checks=good + [{**good[0], 'claim': one}])
        out = self.call('check', 'enrich', code=1)
        self.assertNotIn('筋繩', out)
        self.assertIn('荒漠', out)
        note = {'claim': two, 'note': '編者說明', 'ok': True}
        self.record(checks=good + [{**good[0], 'claim': one}, note])
        self.call('check', 'enrich')
        self.record(checks=good + [{**good[0], 'claim': one}] + [note] * 4)
        self.assertIn('note 項最多', self.call('check', 'enrich', code=1))
        self.record(checks=good + [{**good[0], 'claim': one}, {**note, 'claim': one + two}])
        self.assertIn('一項只能有一句', self.call('check', 'enrich', code=1))
        page = Path(s['worktree']) / A
        many = ''.join(f'第{x}句是一段需要查證的敘述。' for x in '一二三四')
        page.write_text(PAGE + many, encoding='utf-8')
        self.record(checks=good + [{**good[0], 'claim': many}])
        self.assertIn('要拆開', self.call('check', 'enrich', code=1))

    def test_odd_records_and_unusable_sources(self):
        self.call('start', 'enrich')
        s = self.record()
        good = json.loads(Path(s['record']).read_text(encoding='utf-8'))['checks']
        fake = {**good[0], 'quote': 'The snake swallowed the sisters'}
        for odd, said in (({**fake, 'note': 'matches'}, '原句不在'), ({**fake, 'note': None}, '原句不在'),
                          ({**good[0], 'quote': None}, '缺 url 或 quote'), ({**good[0], 'claim': ['x']}, '缺 claim'),
                          ({**good[0], 'quote': 'snake'}, '原句不在'),
                          ({**good[0], 'quote': 'snake ... cord ... called ... mother'}, '原句不在'),
                          ({**good[0], 'url': f'{WEB}/w?search=snake'}, '搜尋結果頁')):
            self.record(checks=good + [odd])
            self.assertIn(said, self.call('check', 'enrich', code=1))
        self.record(checks=[{**c, 'note': None} for c in good])
        self.call('check', 'enrich')
        bad_urls = [f'{WEB}/blank', f'{WEB}/gone', 'http://127.0.0.1:bad/']
        self.record(checks=good + [{**good[0], 'url': u} for u in bad_urls])
        self.assertIn('超過三分之一', self.call('check', 'enrich', code=1))

    def test_references_with_subheadings_are_not_sentences(self):
        sys.path.insert(0, str(HERE))
        from auto_branch import sentences
        text = PAGE + '## 參考文獻\n\n### 原始文獻\n\n- 這一行是書目所以不必逐句查證\n\n## 補充\n\n這一句在書目之後仍要查證。\n'
        self.assertEqual(sentences(text), ['這一句在書目之後仍要查證。'])

    def test_repeated_start_keeps_the_same_page(self):
        self.call('start', 'enrich')
        first = self.state()
        self.edit(A)
        for _ in range(3):
            out = self.call('start', 'enrich')
            self.assertIn('已經開始過', out)
            self.assertIn(first['record'], out)
        self.assertEqual(self.state(), first)
        self.assertIn('改', (Path(first['worktree']) / A).read_text(encoding='utf-8'))
        self.call('finish', 'enrich')
        self.assertIn('STOP 這一輪已經收尾', self.call('start', 'enrich', code=1))
        tried = (self.space / '.wukong/progress/mythos-enrich/attempted.txt').read_text(encoding='utf-8')
        self.assertEqual(tried.splitlines(), [A])

    def test_squashed_quote_is_rejected(self):
        self.call('start', 'enrich')
        s = self.record()
        good = json.loads(Path(s['record']).read_text(encoding='utf-8'))['checks']
        self.record(checks=good + [{**good[0], 'quote': 'thesnakemotherscordcalledtoonfillerfillerfillerfiller'}])
        self.assertIn('沒有空格', self.call('check', 'enrich', code=1))

    def test_page_without_conclusion_is_tried_twice(self):
        picked = []
        for _ in range(3):
            self.next_round('enrich')
            self.call('start', 'enrich')
            picked.append(self.state()['page'])
            self.call('finish', 'enrich')
        self.assertEqual(picked, [A, A, B])
        self.assertEqual(self.git('branch', '--list', 'auto/*'), '')

    def test_withdraw_is_done_and_interrupted_run_is_cleaned(self):
        self.call('start', 'enrich')
        self.record(verdict='withdraw')
        self.next_round('enrich')
        self.assertIn('先收尾', self.call('start', 'enrich'))
        self.assertEqual(self.state()['page'], B)
        self.assertEqual(len(self.git('worktree', 'list').splitlines()), 2)

    def test_stops_when_three_branches_wait(self):
        for i in range(3):
            self.git('checkout', '-qb', f'auto/w{i}')
            self.git('commit', '-q', '--allow-empty', '-m', 'w')
            self.git('push', '-q', 'origin', f'auto/w{i}')
            self.git('checkout', '-q', 'master')
        self.assertIn('STOP 等待人工審閱', self.call('start', 'analysis', code=1))
        self.assertFalse((self.space / 'worktrees' / 'analysis.json').exists())

    def test_analysis_one_article_and_retry_after_ci_failure(self):
        self.call('start', 'analysis')
        self.edit('analyses/old.md', 'BAD' + '壞' * 400, 'analysis')
        self.assertIn('[ERROR] 壞', self.call('submit', 'analysis', code=1))
        old = Path(self.state('analysis')['worktree']) / 'analyses/old.md'
        old.write_text('好\n', encoding='utf-8')
        self.assertIn('至少要新增', self.call('submit', 'analysis', code=1))
        old.write_text('好' * 400 + '\n', encoding='utf-8')
        self.call('submit', 'analysis')
        self.call('finish', 'analysis')
        self.next_round('analysis')
        self.call('start', 'analysis')
        self.edit('analyses/new.md', '新\n', 'analysis')
        self.edit(A, '改\n', 'analysis')
        self.assertIn('一篇', self.call('submit', 'analysis', code=1))
        self.remote_master_unchanged()

    def test_failed_push_keeps_commit(self):
        self.call('start', 'enrich')
        s = self.record()
        self.edit(A)
        hook = self.remote / 'hooks' / 'pre-receive'
        hook.write_text('#!/bin/sh\nexit 1\n')
        hook.chmod(0o755)
        self.call('submit', 'enrich', code=1)
        self.assertIn('保留在本機', self.call('finish', 'enrich'))
        self.assertIn(s['branch'], self.git('branch', '--list', 'auto/*'))
        self.next_round('enrich')
        self.call('start', 'enrich')
        self.record()
        self.edit(B)
        self.call('submit', 'enrich', code=1)
        hook.unlink()
        self.assertIn('已推送', self.call('submit', 'enrich'))

    def test_executor_commit_is_still_checked(self):
        self.call('start', 'enrich')
        s = self.state()
        self.edit(A)
        self.git('commit', '-qam', 'x\n\nCo-Authored-By: AI', cwd=s['worktree'])
        self.assertIn('擋下', self.call('submit', 'enrich', code=1))
        self.assertEqual(self.git('ls-remote', '--heads', 'origin', 'auto/*'), '')
        self.record()
        self.call('submit', 'enrich')
        self.assertEqual(self.git('log', '--format=%B', f'origin/master..{s["branch"]}'), '查證'.join(['content: ', ' x/gods/中文 頁']))

    def test_bad_state_and_record_do_not_block_next_run(self):
        self.call('start', 'enrich')
        s = self.state()
        self.edit(A)
        for bad in ('[]', '{"checks": ["a"]}', '{"file": "x", "checks": {"a": 1}}', 'x'):
            Path(s['record']).write_text(bad)
            self.assertIn('擋下', self.call('submit', 'enrich', code=1))
        (self.space / 'worktrees' / 'enrich.json').write_text('')
        self.next_round('enrich')
        self.call('start', 'enrich')

    def test_indexes_built_by_executor_and_deletion(self):
        self.call('start', 'analysis')
        self.edit('analyses/new.md', '新\n', 'analysis')
        self.edit('metadata.json', '9\n', 'analysis')
        self.edit('analyses/README.md', '9\n', 'analysis')
        self.call('submit', 'analysis')
        self.call('finish', 'analysis')
        self.next_round('analysis')
        self.call('start', 'analysis')
        (Path(self.state('analysis')['worktree']) / 'analyses/README.md').unlink()
        (Path(self.state('analysis')['worktree']) / 'analyses/old.md').unlink()
        self.assertIn('不可刪除', self.call('submit', 'analysis', code=1))


if __name__ == '__main__':
    unittest.main()
