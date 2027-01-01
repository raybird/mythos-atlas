#!/usr/bin/env python3
"""quality_checks.py 的回歸測試，案例取自 2026-12 真正出過的問題。"""
import unittest

import quality_checks as q

GOOD_REFS = '\n## 參考文獻\n\n' + '\n'.join(
    f'- West, M. L. *The Orphic Poems*. Clarendon Press, 198{i}.' for i in range(5))


def rules(kind, text):
    return {rule for rule, _ in q.check_page(kind, text)}


class TestPageRules(unittest.TestCase):
    def test_good_page_passes(self):
        self.assertEqual(rules('analyses', '# 題\n\n' + '神話' * 1500 + GOOD_REFS), set())

    def test_short_page_and_missing_refs(self):
        self.assertEqual(rules('themes', '# 題\n\n' + '神' * 500), {'short', 'refs'})

    def test_synthesis_needs_no_refs(self):
        self.assertEqual(rules('analyses', '# 題\n\n' + '神' * 2000), set())
        self.assertEqual(q.check_page('cultures', '# 題\n\n' + '神' * 600, synthesis=True), [])

    def test_untitled_only_checked_in_sourced_layer(self):
        refs = '\n## 參考文獻\n\n1. 戴安娜·埃克（Diana L. Eck），《恆河：神話與宗教》，牛津大學出版社，1982。'
        text = '# 題\n\n' + '神' * 2000 + refs
        self.assertIn('untitled', rules('themes', text))
        self.assertIn('untitled', rules('cultures', text))
        self.assertNotIn('untitled', rules('analyses', text))
        self.assertEqual(q.check_page('cultures', text, synthesis=True), [])

    def test_labels_and_unverified_reading_list_do_not_count(self):
        text = ('---\ntype: analysis\nlayer: synthesis\n---\n# 題\n\n' + q.page_meta.NOTICE_UNVERIFIED
                + '\n\n' + '神' * 1990 + '\n## ' + q.page_meta.UNVERIFIED_HEADING + '\n\n- ' + '書' * 100)
        self.assertEqual(rules('analyses', text), {'short'})

    def test_reference_text_does_not_count_as_body(self):
        text = '# 題\n\n' + '神' * 100 + '\n## 參考文獻\n\n' + '- 書名書名\n' * 1000
        self.assertIn('short', rules('analyses', text))

    def test_garbled_names(self):
        for bad in ('佩ンギ文出版社', '斯諾里·斯迪urluson（Snorri Sturluson）', '伊邪那agi（Izanagi）'):
            self.assertTrue(q.GARBLED.search(bad), bad)
        for ok in ('川ノ上遺跡', '火之カムイ與人', '海地的manbo（女祭司）', '流し的燈籠', '關ヶ原之戰',
                   '羅馬的 lectisternium（神宴）'):
            self.assertFalse(q.GARBLED.search(ok), ok)

    def test_untitled_foreign_book(self):
        self.assertTrue(q.UNTITLED.search(
            '\n1. 戴安娜·埃克（Diana L. Eck），《恆河：神話與宗教》，牛津大學出版社，1982。'))
        for ok in ('- 弗雷澤（Frazer）．《金枝》（徐育新等譯）．大眾文藝出版社，1998',
                   '\n- 希羅多德（Herodotus）．《歷史》3.102–105。',
                   '- 袁珂．《中國神話傳說》．人民文學出版社，1998'):
            self.assertFalse(q.UNTITLED.search(ok), ok)


class TestRepoRules(unittest.TestCase):
    def test_similar_pairs(self):
        a = ''.join(chr(0x4e00 + i * 7 % 3000) for i in range(900))
        b = ''.join(chr(0x4e00 + i * 11 % 3000 + 3000) for i in range(900))
        fill = {f'f{k}': ''.join(chr(0x4e00 + (i * (13 + 2 * k)) % 3000 + 6000) for i in range(900))
                for k in range(8)}
        names = [p[1:] for p in q.similar_pairs({'a': a, 'a2': a[:800], 'b': b, **fill})]
        self.assertEqual(names, [('a', 'a2')])

    def test_case_collisions(self):
        self.assertEqual(q.case_collisions(['g/Demeter.md', 'g/demeter.md', 'g/Zeus.md']),
                         [['g/Demeter.md', 'g/demeter.md']])


if __name__ == '__main__':
    unittest.main()
