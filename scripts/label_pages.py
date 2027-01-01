#!/usr/bin/env python3
"""替還沒有 frontmatter 的內容頁加上初次標示。規則見 docs/content-quality/plan.md。

Usage:
  python3 scripts/label_pages.py [--suspects FILE] [--write]

預設只列統計。已有 frontmatter 的頁不動。
"""

import argparse
import json
import re
from collections import Counter

import page_meta

LEDGER = page_meta.ROOT / 'docs' / 'content-quality' / 'ledger.json'


def refs_checked(entry):
    """發想頁的書目曾經核對：保留下來的每一筆都有網址。"""
    if not entry or entry.get('verdict') != 'fixed':
        return False
    kept = [r for r in entry.get('refs', []) if r.get('status') != 'removed']
    return bool(kept) and all(re.search(r'https?://', str(r.get('url', ''))) for r in kept)


def label(rel, text, suspects, ledger):
    """回傳加上標示後的全文。ledger: {路徑: 紀錄}。"""
    if page_meta.split_frontmatter(text)[0]:
        return text
    meta = page_meta.page_info(rel)
    entry = ledger.get(rel)
    if meta['layer'] == 'sourced':
        if rel in suspects:
            meta['verification'] = 'suspect'
        elif entry and entry.get('verdict') == 'fixed':
            meta['verification'] = 'reviewed'
            meta['verified_on'] = ('2027-01-01' if entry.get('batch') == 'AA-suspect-2027-01-01'
                                   else '2026-12-31')
        elif meta['type'] == 'culture':
            meta['verification'] = 'partial'
            meta['verified_on'] = '2027-01-01'
        else:
            meta['verification'] = 'unverified'
    else:
        text = _mark_synthesis(rel, text, refs_checked(entry))
    newline = '\r\n' if '\r\n' in text else '\n'
    lines = ['---'] + [f'{k}: {meta[k]}' for k in page_meta.FIELDS if k in meta] + ['---']
    return newline.join(lines) + newline + text


def _mark_synthesis(rel, text, checked):
    newline = '\r\n' if '\r\n' in text else '\n'
    title = re.search(r'^#[ \t]+[^\r\n]*', text, re.M)
    if not title:
        raise ValueError(f'{rel}: 沒有 H1，無法加提示行')
    if not checked:
        marks = list(page_meta.REF_HEADING.finditer(text))
        if marks:
            start, end = marks[-1].span(1)
            text = text[:start] + page_meta.UNVERIFIED_HEADING + text[end:]
    if any(notice in text for notice in page_meta.NOTICES):
        return text
    notice = page_meta.NOTICE_CHECKED if checked else page_meta.NOTICE_UNVERIFIED
    head, rest = text[:title.end()], text[title.end():]
    rest = rest[len(newline):] if rest.startswith(newline) else rest
    if rest and not rest.startswith(newline):
        rest = newline + rest  # 空一行，避免下一段被併進引言
    return head + newline * 2 + notice + newline + rest


def main():
    parser = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    parser.add_argument('--write', action='store_true', help='寫入檔案')
    parser.add_argument('--suspects', help='可疑頁面清單，一行一個相對路徑')
    args = parser.parse_args()

    suspects = set()
    if args.suspects:
        with open(args.suspects, encoding='utf-8') as f:
            suspects = {line.strip() for line in f if line.strip()}
    ledger = {e['file']: e for e in json.loads(LEDGER.read_text(encoding='utf-8'))}
    pages = page_meta.content_pages()
    unknown = sorted(suspects - set(pages))
    if unknown:
        parser.error('可疑清單中有不存在的內容頁：' + '、'.join(unknown))

    stats, changed = Counter(), 0
    for rel in pages:
        path = page_meta.ROOT / rel
        text = path.read_bytes().decode('utf-8')
        new = label(rel, text, suspects, ledger)
        meta, body = page_meta.parse(new)
        key = meta.get('verification') or ('書目曾經核對' if page_meta.NOTICE_CHECKED in body else '未查證提示')
        stats[(meta.get('layer'), meta.get('type'), key)] += 1
        if new != text:
            changed += 1
            if args.write:
                path.write_bytes(new.encode('utf-8'))

    for (layer, kind, key), n in sorted(stats.items(), key=str):
        print(f'{layer}\t{kind}\t{key}\t{n}')
    totals = Counter()
    for (layer, _, key), n in stats.items():
        totals[(layer, key)] += n
    print('--- 合計')
    for (layer, key), n in sorted(totals.items(), key=str):
        print(f'{layer}\t{key}\t{n}')
    print(f'內容頁 {len(pages)}；{"已寫入" if args.write else "待寫入（加 --write）"} {changed}')


if __name__ == '__main__':
    main()
