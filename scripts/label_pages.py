#!/usr/bin/env python3
"""替還沒有 frontmatter 的內容頁加上初次標示。規則見 docs/content-quality/plan.md。

Usage:
  python3 scripts/label_pages.py [--suspects FILE] [--write]

預設只列統計。已有 frontmatter 的頁不動。
"""

import argparse
import json
from collections import Counter

import page_meta

LEDGER = page_meta.ROOT / 'docs' / 'content-quality' / 'ledger.json'


def label(rel, text, suspects, ledger):
    """回傳加上標示後的全文。ledger: {路徑: 紀錄}。"""
    if page_meta.split_frontmatter(text)[0]:
        return text
    meta = page_meta.page_info(rel)
    entry = ledger.get(rel)
    if not page_meta.h1_match(text):
        raise ValueError(f'{rel}: 第一個非空行不是 H1')
    if meta['layer'] == 'sourced':
        if rel in suspects:
            meta['verification'] = 'suspect'
        elif entry and entry.get('verdict') == 'fixed':
            meta['verification'] = 'partial' if entry.get('unsure') else 'reviewed'
            meta['verified_on'] = ('2027-01-01' if entry.get('batch') == 'AA-suspect-2027-01-01'
                                   else '2026-12-31')
        else:
            meta['verification'] = 'unverified'
    else:
        text = mark_synthesis(text)
    newline = '\r\n' if '\r\n' in text else '\n'
    lines = ['---'] + [f'{k}: {meta[k]}' for k in page_meta.FIELDS if k in meta] + ['---']
    return newline.join(lines) + newline + text


def mark_synthesis(text):
    """加提示行，並把全部書目標題改成未查證的寫法。text 必須有 H1。"""
    newline = '\r\n' if '\r\n' in text else '\n'
    for mark in reversed(list(page_meta.REF_HEADING.finditer(text))):
        start, end = mark.span(1)
        text = text[:start] + page_meta.UNVERIFIED_HEADING + text[end:]
    if page_meta.NOTICE in text:
        return text
    end = page_meta.h1_match(text).end()
    head, rest = text[:end], text[end:]
    rest = rest[len(newline):] if rest.startswith(newline) else rest
    if rest and not rest.startswith(newline):
        rest = newline + rest  # 空一行，避免下一段被併進引言
    return head + newline * 2 + page_meta.NOTICE + newline + rest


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

    stats, writes, failures = Counter(), [], []
    for rel in pages:
        path = page_meta.ROOT / rel
        text = path.read_bytes().decode('utf-8')
        try:
            new = label(rel, text, suspects, ledger)
        except ValueError as e:
            failures.append(str(e))
            continue
        meta = page_meta.parse(new)[0]
        stats[(meta.get('layer'), meta.get('type'), meta.get('verification') or '無狀態')] += 1
        if new != text:
            writes.append((path, new))
    if failures:  # 全部沒問題才寫，避免只寫一半
        parser.error('無法標示：\n' + '\n'.join(failures))
    if args.write:
        for path, new in writes:
            path.write_bytes(new.encode('utf-8'))
    changed = len(writes)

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
