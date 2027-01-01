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
FIXED = {'verdict': 'fixed', 'batch': 'round4', 'unsure': []}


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
        good = f'{head}---\n# T\n\n{m.NOTICE}\n'
        self.assertEqual(m.validate('analyses/x.md', good), [])
        self.assertTrue(m.validate('analyses/x.md', f'{head}---\n# T\n\n內文\n'))
        self.assertTrue(m.validate('analyses/x.md', good.replace('---\n# T', 'verification: partial\n---\n# T')))


class TestLabel(unittest.TestCase):
    def test_sourced_branches(self):
        self.assertEqual(meta_of(GOD)['verification'], 'unverified')
        self.assertEqual(meta_of(GOD, suspects=[GOD], entry=FIXED)['verification'], 'suspect')
        clean = meta_of(GOD, entry=FIXED)
        self.assertEqual((clean['verification'], clean['verified_on']), ('reviewed', '2026-12-31'))
        doubtful = meta_of(GOD, entry=dict(FIXED, unsure=['情節依既有知識撰寫']))
        self.assertEqual((doubtful['verification'], doubtful['verified_on']), ('partial', '2026-12-31'))
        late = dict(FIXED, batch='AA-suspect-2027-01-01')
        self.assertEqual(meta_of(GOD, entry=late)['verified_on'], '2027-01-01')
        index = meta_of('cultures/new/index.md')
        self.assertEqual(index['verification'], 'unverified')
        self.assertNotIn('verified_on', index)
        self.assertEqual(meta_of(GOD, entry=dict(FIXED, verdict='withdraw'))['verification'], 'unverified')

    def test_sourced_body_unchanged(self):
        new = label_pages.label(GOD, PAGE, set(), {})
        self.assertEqual(m.parse(new)[1], PAGE)
        self.assertEqual(m.validate(GOD, new), [])

    def test_synthesis_rewrites_every_reference_heading(self):
        text = '# T\n\n內文\n\n## 參考資料\n\n甲\n\n### 參考文獻\n\n- A\n'
        new = label_pages.label(COMP, text, {COMP}, {COMP: FIXED})
        expected = text.replace('# T\n', f'# T\n\n{m.NOTICE}\n').replace(
            '## 參考資料', f'## {m.UNVERIFIED_HEADING}').replace('### 參考文獻', f'### {m.UNVERIFIED_HEADING}')
        self.assertEqual(m.parse(new)[1], expected)
        self.assertEqual(m.validate(COMP, new), [])

    def test_notice_does_not_swallow_next_line(self):
        new = label_pages.label(COMP, '# T\n內文\n', set(), {})
        self.assertIn(f'{m.NOTICE}\n\n內文\n', new)

    def test_rerun_is_noop(self):
        for rel in (GOD, COMP):
            once = label_pages.label(rel, PAGE, set(), {})
            self.assertEqual(label_pages.label(rel, once, {rel}, {rel: FIXED}), once)


class TestPageShape(unittest.TestCase):
    HEAD = '---\ntype: analysis\nlayer: synthesis\n---\n'

    def test_first_line_must_be_h1(self):
        fenced = '~~~sh\n# 假標題\n~~~\n# 真標題\n'
        self.assertEqual(m.h1(fenced), '')
        for rel in (GOD, COMP):
            with self.assertRaisesRegex(ValueError, '第一個非空行不是 H1'):
                label_pages.label(rel, fenced, set(), {})
        for rel, head in (('analyses/x.md', self.HEAD), (GOD, '---\ntype: god\nculture: greek\n'
                          'layer: sourced\nverification: unverified\n---\n')):
            self.assertTrue(any('H1' in p for p in m.validate(rel, head + fenced)), rel)
        self.assertEqual(m.h1('\n# 題 \r\n'), '題')

    def test_synthesis_rejects_ordinary_reference_heading(self):
        text = f'{self.HEAD}# T\n\n{m.NOTICE}\n\n## 參考文獻\n\n- X\n'
        self.assertEqual(len(m.validate('analyses/x.md', text)), 1)
        self.assertEqual(m.validate('analyses/x.md', text.replace('參考文獻', m.UNVERIFIED_HEADING)), [])

    def test_pipe_in_filename(self):
        self.assertTrue(any('直線' in p for p in m.validate('analyses/a|b.md', PAGE)))

    def test_sourced_references_must_not_cite_synthesis(self):
        links = ('[a](../../../analyses/x.md)', '[b](../comparisons/y.md)', '[c](../../roman/comparisons/z%20z.md#h)')
        for link in links:
            body = f'# T\n\n## 參考文獻\n\n### 學術著作\n\n- {link}\n'
            self.assertTrue(m.synthesis_sources(GOD, body), link)
        ok = (f'# T\n\n## 相關主題\n\n- {links[0]}\n\n## 參考文獻\n\n- [d](Hera.md)\n'
              f'- [e](https://x.org/analyses/a.md)\n\n## 相關條目\n\n- {links[1]}\n')
        self.assertEqual(m.synthesis_sources(GOD, ok), [])


    def test_reference_style_links_in_bibliography(self):
        defs = '[S0]: ../../../analyses/x.md\n[s1]: <../comparisons/y.md> "題"\n'
        uses = '## 參考文獻\n\n- [甲][s0]\n- [s1][]\n- [S1]\n'
        for body in (f'# T\n\n{uses}\n{defs}', f'# T\n\n{uses}\n## 附\n\n{defs}', f'# T\n\n{defs}\n{uses}'):
            self.assertEqual(len(m.synthesis_sources(GOD, body)), 3, body)
        unused = f'# T\n\n見 [甲][s0]。\n\n## 參考文獻\n\n- [乙](Hera.md)\n- [x] 無定義\n\n{defs}'
        self.assertEqual(m.synthesis_sources(GOD, unused), [])

    def test_indented_code_is_not_h1(self):
        for indented in ('    # 程式碼\n', '\t# 程式碼\n', '\n  \t# 程式碼\n'):
            self.assertEqual(m.h1(indented), '', repr(indented))
            with self.assertRaisesRegex(ValueError, '第一個非空行不是 H1'):
                label_pages.label(COMP, indented, set(), {})
            page = f'{self.HEAD}{indented}\n{m.NOTICE}\n'
            self.assertTrue(any('H1' in p for p in m.validate('analyses/x.md', page)), repr(indented))
        self.assertEqual(m.h1('\n \n   # 題\n'), '題')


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
                f'# 手寫標題\n\n| 手寫 | 表格 |\n\n{b.START}\n舊\n{b.END}\n\n- [手寫](Zeus.md)\n| 手寫 | 標記 |\n')
            put('cultures/greek/README.md', '# 希臘\n\n- [神祇列表](gods/) — 9 位神祇\n其他\n')
            put('README.md', '<!-- STATS_START -->9<!-- STATS_END -->\n<!-- CULTURES_START -->\n'
                '| [希臘神話](cultures/greek/) | 區 | 9 | 9 | 9 |\n<!-- CULTURES_END -->\n'
                '<!-- ANALYSES_START -->\n> 文章。共 667 篇。\n- [共 5 篇](analyses/x.md)\n... 及另外 409 篇\n'
                '<!-- ANALYSES_END -->\n')
            put('cultures/greek/comparisons/README.md', '| 手寫 |\n')
            with self.assertRaisesRegex(b.MarkerError, 'comparisons/README.md'):
                b.expected(root)
            (root / 'cultures/greek/comparisons/README.md').unlink()
            for rel, text in b.expected(root).items():
                put(rel, text)
            self.assertEqual(b.stale(root), [])

            index = (root / 'cultures/greek/gods/README.md').read_text(encoding='utf-8')
            self.assertTrue(index.startswith(f'# 手寫標題\n\n| 手寫 | 表格 |\n\n{b.START}\n| 檔案 | 名稱 | 查證 |'))
            self.assertTrue(index.endswith(f'{b.END}\n\n- [手寫](Zeus.md)\n| 手寫 | 標記 |\n'))
            self.assertNotIn('舊', index)
            created = (root / 'cultures/greek/comparisons/README.md').read_text(encoding='utf-8')
            self.assertTrue(created.startswith(f'# 希臘神話 — 跨文化比較\n\n{b.START}\n'))
            self.assertIn('| [a b (c)](a%20b%20(c).md) | 題 (T) | 未查證 |', index)
            self.assertIn('— 2 位神祇\n其他', (root / 'cultures/greek/README.md').read_text(encoding='utf-8'))
            readme = (root / 'README.md').read_text(encoding='utf-8')
            self.assertIn('| 區 | 2 | 0 | 1 |', readme)
            self.assertIn('<!-- STATS_START -->9<!-- STATS_END -->', readme)
            self.assertIn('> 文章。共 1 篇。\n- [共 5 篇](analyses/x.md)\n... 及另外 0 篇\n', readme)
            put('README.md', readme.replace('共 1 篇', '共 667 篇'))
            self.assertEqual(b.stale(root), ['README.md'])
            put('README.md', readme)
            self.assertIn('| 1 | x.md | 題 (T) |', (root / 'analysis-index.md').read_text(encoding='utf-8'))
            rows = json.loads((root / 'metadata.json').read_text(encoding='utf-8'))
            self.assertEqual(len(rows), 4)

            put(GOD, (root / GOD).read_text(encoding='utf-8').replace('# 題 (T)', '# 新題'))
            self.assertEqual(b.stale(root), ['cultures/greek/gods/README.md', 'metadata.json'])


    def test_keeps_crlf(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'analyses').mkdir()
            (root / 'cultures').mkdir()
            (root / '_catalog.json').write_text('{"cultures": []}', encoding='utf-8')
            (root / 'analyses/x.md').write_text(label_pages.label('analyses/x.md', PAGE, set(), {}), encoding='utf-8')
            readme = root / 'analyses/README.md'
            head, tail = f'# 手寫\r\n\r\n{b.START}\r\n'.encode(), f'{b.END}\r\n\r\n手寫\n尾\r\n'.encode()
            readme.write_bytes(head + b'stale\r\n' + tail)
            top = root / 'README.md'
            top.write_bytes('<!-- ANALYSES_START -->\r\n- [甲](analyses/x.md)\r\n... 及另外 9 篇\r\n'
                            '<!-- ANALYSES_END -->\r\n'.encode())
            (root / 'analysis-index.md').write_bytes(b'stale\r\n')
            b.write(root)
            new = readme.read_bytes()
            self.assertTrue(new.startswith(head) and new.endswith(tail), new)
            region = new[len(head):-len(tail)]
            self.assertEqual(region.count(b'\n'), region.count(b'\r\n'))
            self.assertIn('及另外 0 篇\r\n'.encode(), top.read_bytes())
            index = (root / 'analysis-index.md').read_bytes()
            self.assertEqual(index.count(b'\n'), index.count(b'\r\n'))
            self.assertEqual(b.stale(root), [])


def load_regen():
    spec = importlib.util.spec_from_file_location('regen', m.ROOT / 'regenerate_all.py')
    regen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(regen)
    return regen


class TestRegenKeepsFrontmatter(unittest.TestCase):
    def test_new_culture_page_has_frontmatter(self):
        regen = load_regen()
        rel = 'cultures/new/index.md'
        with tempfile.TemporaryDirectory() as td:
            regen.REPO = td
            regen.write_file(rel, ['# 新文化\n'])
            text = (Path(td) / rel).read_text(encoding='utf-8')
            self.assertEqual(m.validate(rel, text), [])
            self.assertEqual(m.parse(text)[0], {'type': 'culture', 'culture': 'new', 'layer': 'sourced',
                                                'verification': 'unverified'})
            # 既有但沒有 frontmatter 的頁面不補
            (Path(td) / rel).write_text('# 舊\n', encoding='utf-8')
            regen.write_file(rel, ['# 新文化\n'])
            self.assertEqual((Path(td) / rel).read_text(encoding='utf-8'), '# 新文化\n')

    def test_write_and_compare(self):
        regen = load_regen()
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
