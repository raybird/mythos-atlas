#!/usr/bin/env python3
"""page_meta.py、label_pages.py、build_indexes.py 與 regenerate_all.py 保留 frontmatter 的測試。"""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

import build_indexes as b
import label_pages
import page_meta as m

GOD = 'cultures/greek/gods/Zeus.md'
COMP = 'cultures/greek/comparisons/sky.md'
PAGE = '# 題 (T)\n\n內文\n\n## 參考文獻\n\n- A\n'
CHECKED = {'verdict': 'fixed', 'batch': 'round4',
           'refs': [{'status': 'verified', 'url': 'https://a'}, {'status': 'removed', 'url': ''}]}


def meta_of(rel, text=PAGE, suspects=(), entry=None):
    return m.parse(label_pages.label(rel, text, set(suspects), {rel: entry} if entry else {}))[0]


class TestParseAndPaths(unittest.TestCase):
    def test_parse(self):
        text = '---\ntype: god\nlayer: sourced\n---\n# T\n'
        self.assertEqual(m.parse(text), ({'type': 'god', 'layer': 'sourced'}, '# T\n'))
        self.assertEqual(''.join(m.split_frontmatter(text)), text)
        for plain in ('# T\n\n---\nx: 1\n---\n', '---\n\n# T\n---\n', '---\ntype: god\n# T\n'):
            self.assertEqual(m.parse(plain), ({}, plain))
        self.assertEqual(m.h1(text), 'T')

    def test_page_info(self):
        self.assertEqual(m.page_info(GOD), {'type': 'god', 'culture': 'greek', 'layer': 'sourced'})
        self.assertEqual(m.page_info(COMP)['layer'], 'synthesis')
        self.assertEqual(m.page_info('cultures/greek/index.md')['type'], 'culture')
        self.assertEqual(m.page_info('analyses/x.md'), {'type': 'analysis', 'layer': 'synthesis'})
        self.assertEqual(m.page_info('themes/x.md'), {'type': 'theme', 'layer': 'sourced'})
        for rel in ('themes/00-index.md', 'analyses/README.md', 'cultures/greek/README.md',
                    'cultures/00-index.md', 'references/cross-ref.md'):
            self.assertIsNone(m.page_info(rel), rel)

    def test_ref_heading(self):
        for title in ('參考文獻', '參考來源', m.UNVERIFIED_HEADING):
            self.assertTrue(m.REF_HEADING.search(f'## {title}\n'), title)
        self.assertFalse(m.REF_HEADING.search('## 延伸閱讀（本專案既有分析）\n'))


class TestValidate(unittest.TestCase):
    def god(self, extra):
        return m.validate(GOD, f'---\ntype: god\nculture: greek\nlayer: sourced\n{extra}---\n# T\n')

    def test_sourced(self):
        self.assertEqual(self.god('verification: unverified\n'), [])
        self.assertEqual(self.god('verification: partial\nverified_on: 2027-01-01\n'), [])
        for bad in ('', 'verification: done\n', 'verification: reviewed\n',
                    'verification: reviewed\nverified_on: 2027-13-01\n',
                    'verification: suspect\nverified_on: 2027-01-01\n',
                    'verification: unverified\nfoo: 1\n',
                    'verification: unverified\nverification: unverified\n'):
            self.assertTrue(self.god(bad), bad)

    def test_wrong_path_fields_and_missing(self):
        self.assertTrue(m.validate(GOD, PAGE))
        self.assertTrue(m.validate(GOD, '---\ntype: story\nculture: roman\nlayer: synthesis\n---\n# T\n'))

    def test_synthesis(self):
        head = '---\ntype: analysis\nlayer: synthesis\n'
        good = f'{head}---\n# T\n\n{m.NOTICE_UNVERIFIED}\n'
        self.assertEqual(m.validate('analyses/x.md', good), [])
        self.assertTrue(m.validate('analyses/x.md', f'{head}---\n# T\n\n內文\n'))
        self.assertTrue(m.validate('analyses/x.md', good.replace('---\n# T', 'verification: partial\n---\n# T')))


class TestLabel(unittest.TestCase):
    def test_sourced_branches(self):
        self.assertEqual(meta_of(GOD)['verification'], 'unverified')
        self.assertEqual(meta_of(GOD, suspects=[GOD], entry=CHECKED)['verification'], 'suspect')
        self.assertEqual(meta_of(GOD, entry=CHECKED)['verified_on'], '2026-12-31')
        late = dict(CHECKED, batch='AA-suspect-2027-01-01')
        self.assertEqual(meta_of(GOD, entry=late)['verified_on'], '2027-01-01')
        index = meta_of('cultures/greek/index.md')
        self.assertEqual((index['verification'], index['verified_on']), ('partial', '2027-01-01'))
        self.assertEqual(meta_of(GOD, entry=dict(CHECKED, verdict='withdraw'))['verification'], 'unverified')

    def test_sourced_body_unchanged(self):
        new = label_pages.label(GOD, PAGE, set(), {})
        self.assertEqual(m.parse(new)[1], PAGE)
        self.assertEqual(m.validate(GOD, new), [])

    def test_synthesis_unverified_rewrites_only_last_reference_heading(self):
        text = '# T\n\n內文\n\n## 參考資料\n\n甲\n\n### 參考文獻\n\n- A\n'
        new = label_pages.label(COMP, text, {COMP}, {})
        expected = text.replace('# T\n', f'# T\n\n{m.NOTICE_UNVERIFIED}\n').replace(
            '### 參考文獻', f'### {m.UNVERIFIED_HEADING}')
        self.assertEqual(m.parse(new)[1], expected)
        self.assertEqual(m.validate(COMP, new), [])

    def test_synthesis_checked_keeps_heading(self):
        new = label_pages.label(COMP, PAGE, set(), {COMP: CHECKED})
        self.assertEqual(m.parse(new)[1], PAGE.replace('(T)\n', f'(T)\n\n{m.NOTICE_CHECKED}\n'))

    def test_refs_checked_needs_urls(self):
        for refs in ([], [{'status': 'removed', 'url': 'https://a'}], [{'status': 'added', 'url': ''}],
                     [{'status': 'added', 'url': 'https://a'}, {'status': 'added', 'url': 'via x'}]):
            self.assertFalse(label_pages.refs_checked(dict(CHECKED, refs=refs)), refs)
        refs = [{'status': 'added', 'url': 'via luna https://a'}, {'status': 'verified', 'url': 'http://b'}]
        self.assertTrue(label_pages.refs_checked(dict(CHECKED, refs=refs)))

    def test_notice_does_not_swallow_next_line(self):
        new = label_pages.label(COMP, '# T\n內文\n', set(), {})
        self.assertIn(f'{m.NOTICE_UNVERIFIED}\n\n內文\n', new)

    def test_rerun_is_noop(self):
        for rel in (GOD, COMP):
            once = label_pages.label(rel, PAGE, set(), {})
            self.assertEqual(label_pages.label(rel, once, {rel}, {rel: CHECKED}), once)


class TestIndexes(unittest.TestCase):
    def test_write_then_detect_stale(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)

            def put(rel, text):
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / rel).write_text(text, encoding='utf-8')

            put('_catalog.json', json.dumps({'cultures': [{'id': 'greek', 'name': '希臘神話'}]}))
            for rel in (GOD, 'cultures/greek/gods/a b (c).md', COMP, 'analyses/x.md'):
                put(rel, label_pages.label(rel, PAGE, set(), {}))
            put('cultures/greek/gods/README.md',
                '# 舊 — 神祇\n\n手寫說明\n\n| 檔案 | 名稱 |\n|---|---|\n\n---\n*Auto-generated on 2026-08-15*\n')
            put('cultures/greek/README.md', '# 希臘\n\n- [神祇列表](gods/) — 9 位神祇\n其他\n')
            put('README.md', '<!-- STATS_START -->9<!-- STATS_END -->\n<!-- CULTURES_START -->\n'
                '| [希臘神話](cultures/greek/) | 區 | 9 | 9 | 9 |\n<!-- CULTURES_END -->\n'
                '<!-- ANALYSES_START -->\n> 文章。共 667 篇。\n- [共 5 篇](analyses/x.md)\n... 及另外 409 篇\n'
                '<!-- ANALYSES_END -->\n')
            for rel, text in b.expected(root).items():
                put(rel, text)
            self.assertEqual(b.stale(root), [])

            index = (root / 'cultures/greek/gods/README.md').read_text(encoding='utf-8')
            self.assertIn('# 希臘神話 — 神祇\n\n手寫說明\n\n| 檔案 | 名稱 | 查證 |', index)
            self.assertIn('| [a b (c)](a%20b%20(c).md) | 題 (T) | 未查證 |', index)
            self.assertNotIn('Auto-generated', index)
            self.assertIn('— 2 位神祇\n其他', (root / 'cultures/greek/README.md').read_text(encoding='utf-8'))
            readme = (root / 'README.md').read_text(encoding='utf-8')
            self.assertIn('| 區 | 2 | 0 | 1 |', readme)
            self.assertIn('<!-- STATS_START -->9<!-- STATS_END -->', readme)
            self.assertIn('> 文章。共 1 篇。\n- [共 5 篇](analyses/x.md)\n... 及另外 409 篇\n', readme)
            put('README.md', readme.replace('共 1 篇', '共 667 篇'))
            self.assertEqual(b.stale(root), ['README.md'])
            put('README.md', readme)
            self.assertIn('| 1 | x.md | 題 (T) |', (root / 'analysis-index.md').read_text(encoding='utf-8'))
            rows = json.loads((root / 'metadata.json').read_text(encoding='utf-8'))
            self.assertEqual(len(rows), 4)

            put(GOD, (root / GOD).read_text(encoding='utf-8').replace('# 題 (T)', '# 新題'))
            self.assertEqual(b.stale(root), ['cultures/greek/gods/README.md', 'metadata.json'])


class TestRegenKeepsFrontmatter(unittest.TestCase):
    def test_write_and_compare(self):
        spec = importlib.util.spec_from_file_location('regen', m.ROOT / 'regenerate_all.py')
        regen = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(regen)
        block = '---\ntype: theme\nlayer: sourced\nverification: unverified\n---\n'
        with tempfile.TemporaryDirectory() as td:
            regen.REPO = td
            path = Path(td) / 'p.md'
            path.write_text(block + '# 舊\n', encoding='utf-8')
            self.assertEqual(regen.read_current('p.md'), ['# 舊\n'])
            for _ in range(2):
                regen.write_file('p.md', ['# 新\n'])
            self.assertEqual(path.read_text(encoding='utf-8'), block + '# 新\n')


if __name__ == '__main__':
    unittest.main()
