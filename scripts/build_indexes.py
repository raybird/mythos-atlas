#!/usr/bin/env python3
"""由內容頁與 frontmatter 產生索引。

Usage:
  python3 scripts/build_indexes.py          # 檢查是否過期
  python3 scripts/build_indexes.py --write  # 寫入
"""

import json
import re
import sys
from collections import Counter
from pathlib import Path

import page_meta

SECTIONS = {'gods': '神祇', 'stories': '故事', 'comparisons': '跨文化比較'}
STATUS = {'unverified': '未查證', 'suspect': '可疑', 'partial': '部分查證', 'reviewed': '已查證'}
COUNT_LINES = {'gods': '位神祇', 'stories': '則故事', 'comparisons': '篇比較'}

TABLE_LINE = re.compile(r'^\|')
LIST_LINK = re.compile(r'^- \[[^\]]*\]\([^)/]+\.md\)\s*$')
OLD_FOOTER = re.compile(r'^\*(Auto-generated|Updated) on [^*]*\*$')


def link(filename):
    """同目錄連結的目的地；只編碼 Markdown 會解讀錯的字元。"""
    target = filename.replace('%', '%25').replace(' ', '%20').replace('#', '%23').replace('?', '%3F')
    if not re.fullmatch(r'(?:[^()]|\([^()]*\))*', target):
        target = target.replace('(', '%28').replace(')', '%29')
    return target


def cell(text):
    return text.replace('|', '\\|')


def handwritten(text, generated):
    """回傳 (索引內容之前, 之後) 的手寫行；H1、分隔線、舊時間戳記與索引本身不算。"""
    before, after, seen = [], [], False
    for line in text.split('\n'):
        stripped = line.strip()
        if any(p.match(stripped) for p in generated):
            seen = True
        elif not (stripped.startswith('# ') or stripped == '---' or OLD_FOOTER.match(stripped)):
            (after if seen else before).append(line.rstrip())
    return '\n'.join(before).strip('\n'), '\n'.join(after).strip('\n')


def compose(*parts):
    return '\n\n'.join(p for p in parts if p) + '\n'


def read(path):
    return path.read_text(encoding='utf-8') if path.exists() else ''


def load_pages(root):
    pages = []
    for rel in page_meta.content_pages(root):
        text = (root / rel).read_text(encoding='utf-8')
        meta = page_meta.parse(text)[0]
        pages.append({'path': rel, 'title': page_meta.h1(text), 'meta': meta,
                      'info': page_meta.page_info(rel)})
    return pages


def directory_index(root, culture, name, section, pages):
    sourced = section != 'comparisons'
    rows = ['| 檔案 | 名稱 | 查證 |', '|------|------|------|'] if sourced else \
           ['| 檔案 | 名稱 |', '|------|------|']
    for page in pages:
        filename = page['path'].rsplit('/', 1)[1]
        row = f'| [{filename[:-3]}]({link(filename)}) | {cell(page["title"])} |'
        if sourced:
            row += f' {STATUS.get(page["meta"].get("verification"), STATUS["unverified"])} |'
        rows.append(row)
    rel = f'cultures/{culture}/{section}/README.md'
    before, after = handwritten(read(root / rel), [TABLE_LINE])
    return rel, compose(f'# {name} — {SECTIONS[section]}', before, '\n'.join(rows), after)


def analysis_indexes(root, pages):
    rows = ['| 檔案 | 標題 |', '|------|------|']
    numbered = ['| # | 檔案 | 標題 |', '|----|------|------|']
    for i, page in enumerate(pages, 1):
        filename = page['path'].rsplit('/', 1)[1]
        title = cell(page['title'])
        rows.append(f'| [{filename[:-3]}]({link(filename)}) | {title} |')
        numbered.append(f'| {i} | {filename} | {title} |')
    before, after = handwritten(read(root / 'analyses' / 'README.md'), [TABLE_LINE, LIST_LINK])
    yield 'analyses/README.md', compose('# 分析文章目錄', before, '\n'.join(rows), after)
    yield 'analysis-index.md', compose(
        f'# 已分析母題索引（{len(pages)} 篇）',
        '> 由 `scripts/build_indexes.py` 產生，請勿手改。此索引供排程任務快速查詢，避免重複分析。',
        '\n'.join(numbered))


def metadata(pages):
    rows = []
    for page in pages:
        row = {'path': page['path'], 'title': page['title']}
        row.update({k: page['meta'][k] for k in page_meta.FIELDS if k in page['meta']})
        rows.append(json.dumps(row, ensure_ascii=False))
    return '[\n' + ',\n'.join(rows) + '\n]\n'


def verification_report(names, pages):
    counts = {}
    synthesis = Counter()
    for page in pages:
        info = page['info']
        if info['layer'] == 'synthesis':
            synthesis[info['type']] += 1
            continue
        status = page['meta'].get('verification')
        status = status if status in STATUS else 'unverified'
        counts.setdefault(info.get('culture', ''), Counter())[status] += 1

    def row(label, c):
        cells = ' | '.join(str(c[s]) for s in STATUS)
        return f'| {label} | {cells} | {sum(c.values())} |'

    head = ['| 文化 | ' + ' | '.join(STATUS.values()) + ' | 合計 |',
            '|------|' + '------|' * (len(STATUS) + 1)]
    rows = [row(f'{names.get(c, c)} (`{c}`)', counts[c]) for c in sorted(counts) if c]
    if '' in counts:
        rows.append(row('跨文化主題 (`themes`)', counts['']))
    total = sum(counts.values(), Counter())
    rows.append(row('**合計**', total))
    return compose(
        '# 查證進度',
        '> 由 `scripts/build_indexes.py` 依各頁 frontmatter 產生，請勿手改。',
        '## 狀態的意思',
        '- **未查證**：沒查過。\n- **可疑**：已知可疑，尚未查。\n- **部分查證**：只查過主要敘述。\n'
        '- **已查證**：逐頁查證過，但部分書目可能只確認存在、沒有核對內文；'
        '各頁的限度見 [查證紀錄](../docs/content-quality/ledger.json)。',
        '## 資料層',
        '\n'.join(head + rows),
        '## 發想層',
        '發想層是 AI 彙整發想，不考核來源，沒有查證狀態。',
        '\n'.join(['| 類別 | 頁數 |', '|------|------|',
                   f'| 分析文章 | {synthesis["analysis"]} |',
                   f'| 跨文化比較 | {synthesis["comparison"]} |',
                   f'| **合計** | {sum(synthesis.values())} |']))


def expected(root=page_meta.ROOT):
    """回傳 {相對路徑: 應有內容}。"""
    root = Path(root)
    catalog = json.loads((root / '_catalog.json').read_text(encoding='utf-8'))
    names = {c['id']: c['name'] for c in catalog['cultures']}
    pages = load_pages(root)
    by_dir = {}
    for page in pages:
        by_dir.setdefault(page['path'].rsplit('/', 1)[0], []).append(page)

    out = {}
    cultures = sorted(p.name for p in (root / 'cultures').iterdir() if p.is_dir())
    counts = {}
    for culture in cultures:
        base = root / 'cultures' / culture
        counts[culture] = {s: len(by_dir.get(f'cultures/{culture}/{s}', [])) for s in SECTIONS}
        for section in SECTIONS:
            if (base / section).is_dir():
                rel, text = directory_index(root, culture, names.get(culture, culture), section,
                                            by_dir.get(f'cultures/{culture}/{section}', []))
                out[rel] = text
        if (base / 'README.md').exists():
            text = read(base / 'README.md')
            for section, unit in COUNT_LINES.items():
                text = re.sub(rf'(\]\({section}/\) — )\d+( {unit})',
                              rf'\g<1>{counts[culture][section]}\g<2>', text)
            out[f'cultures/{culture}/README.md'] = text

    def table(block):
        def row(m):
            c = counts.get(m.group(2))
            if not c:
                return m.group(0)
            return f'{m.group(1)} {c["gods"]} | {c["stories"]} | {c["comparisons"]} |'
        return re.sub(r'^(\| \[[^\]]*\]\(cultures/([^/)]+)/\) \|[^|\n]*\|) \d+ \| \d+ \| \d+ \|',
                      row, block.group(0), flags=re.M)

    def total(block):
        # 只更新總數那一行；清單與「及另外 N 篇」不動
        count = len(by_dir.get('analyses', []))
        return re.sub(r'(?m)^(>[^\n]*共 )\d+( 篇)', rf'\g<1>{count}\g<2>', block.group(0), count=1)

    readme = read(root / 'README.md')
    if readme:
        readme = re.sub(r'<!-- CULTURES_START -->.*?<!-- CULTURES_END -->', table, readme, flags=re.S)
        out['README.md'] = re.sub(r'<!-- ANALYSES_START -->.*?<!-- ANALYSES_END -->', total,
                                  readme, flags=re.S)
    out.update(analysis_indexes(root, by_dir.get('analyses', [])))
    out['metadata.json'] = metadata(pages)
    out['stats/verification.md'] = verification_report(names, pages)
    return out


def stale(root=page_meta.ROOT):
    return sorted(rel for rel, text in expected(root).items() if read(Path(root) / rel) != text)


def main():
    write = '--write' in sys.argv[1:]
    if set(sys.argv[1:]) - {'--write'}:
        print(__doc__)
        return 2
    root = page_meta.ROOT
    changed = []
    for rel, text in sorted(expected(root).items()):
        if read(root / rel) != text:
            changed.append(rel)
            if write:
                (root / rel).parent.mkdir(parents=True, exist_ok=True)
                (root / rel).write_text(text, encoding='utf-8')
    if write:
        print(f'已更新 {len(changed)} 個索引檔')
        return 0
    for rel in changed:
        print(f'過期：{rel}')
    print(f'{len(changed)} 個索引過期；執行 python3 scripts/build_indexes.py --write' if changed else '索引是最新的')
    return 1 if changed else 0


if __name__ == '__main__':
    sys.exit(main())
