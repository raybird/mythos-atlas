#!/usr/bin/env python3
"""內容品質檢查，由 ci_checks.py 呼叫，也可單獨執行。

2026-11-30 排程換用較弱的模型後，連續一個月產出過短、套版、書目錯亂的頁面，
而當時的 CI 只看「有沒有參考文獻標題」，全部放行。這裡補的是機器判斷得出來的部分；
書目是否真的存在仍要人（或會上網查證的 agent）確認，這裡不保證。

規則：
  short    中文字數（不含參考文獻）低於下限
  refs     參考文獻筆數低於下限（只查資料層）
  garbled  譯名中間夾著片假名或外文字母（例：佩ンギ文、斯迪urluson）
  untitled 外文著作只寫自創中譯書名，沒有原文書名，無法查證（只查資料層）
  similar  兩篇分析文章用字高度雷同
  case     檔名只差大小寫，在 macOS／Windows 會互相覆蓋

既有缺口記在 quality_baseline.txt，只能減少：總數超過 MAX_BASELINE 就失敗。
"""

import math
import re
import subprocess
import sys
from collections import Counter, defaultdict
from pathlib import Path

import page_meta
from page_meta import REF_HEADING

ROOT = Path(__file__).resolve().parent.parent
BASELINE = ROOT / 'scripts' / 'quality_baseline.txt'
MAX_BASELINE = 0  # 由 --write-baseline 之後手動調低；調高等於放寬標準

#          種類          中文字數下限  文獻筆數下限（None 表示不查；analyses 是發想層）
LIMITS = {'analyses': (2000, None), 'themes': (800, 3), 'cultures': (600, 2)}
SIMILAR_THRESHOLD = 0.20  # 2026-12-31 校準：726 篇中 0.20 以上的 9 對全部是真的重複
TOP_TERMS = 300

REF_ITEM = re.compile(r'^\s*(?:[-*]|\d+[.、])\s*\S', re.M)
CJK = re.compile(r'[\u4e00-\u9fff]')
GARBLED = re.compile(
    # 佩ンギ文；排除日文地名的「川ノ上」「關ヶ原」與愛努語 カムイ
    r'[\u4e00-\u9fff](?!カムイ)[\u30a1-\u30cd\u30cf-\u30f4]{1,3}[\u4e00-\u9fff]'
    # 斯迪urluson（Snorri Sturluson）：譯名後半直接抄了原文的字尾
    r'|[\u4e00-\u9fff]([a-z]{3,})（[^）\n]*[A-Za-z]\1[）,，/ ]')
# 「中譯名（Latin Name），《只有中文的書名》，某某出版社，年份」且沒註明譯者
UNTITLED = re.compile(
    r'^(?!.*譯)[ \t]*(?:[-*]|\d+[.、])\s*[\u4e00-\u9fff·‧・．]{2,}（[A-Z][^）\n]*[a-z][^）\n]*）'
    r'[^《A-Za-z\n]{0,8}《[^》A-Za-z\n]+》[^A-Za-z\n]*出版[^A-Za-z\n]*$', re.M)


def split_refs(text):
    """回傳 (正文, 參考文獻區塊)；正文不含 frontmatter 與提示行。"""
    text = page_meta.plain_body(text)
    marks = list(REF_HEADING.finditer(text))
    if not marks:
        return text, ''
    return text[:marks[-1].start()], text[marks[-1].end():]


def content_pages(root=ROOT):
    for path in sorted((root / 'analyses').glob('*.md')):
        yield 'analyses', path
    for path in sorted((root / 'themes').glob('*.md')):
        yield 'themes', path
    for sub in ('gods', 'stories', 'comparisons'):
        for path in sorted((root / 'cultures').glob(f'*/{sub}/*.md')):
            yield 'cultures', path


def check_page(kind, text, synthesis=False):
    """回傳 [(規則, 說明)]。分析文章一律是發想層；比較頁由呼叫者指定。發想層不查書目。"""
    found = []
    body, refs = split_refs(text)
    min_chars, min_refs = LIMITS[kind]
    synthesis = synthesis or min_refs is None
    chars = len(CJK.findall(body))
    if chars < min_chars:
        found.append(('short', f'正文只有 {chars} 個中文字，至少要 {min_chars}'))
    count = len(REF_ITEM.findall(refs))
    if not synthesis and count < min_refs:
        found.append(('refs', f'參考文獻只有 {count} 筆，至少要 {min_refs}'))
    hit = GARBLED.search(text)
    if hit:
        found.append(('garbled', f'譯名夾雜外文字元：「{hit.group(0)}」'))
    hit = not synthesis and UNTITLED.search(refs)
    if hit:
        found.append(('untitled', f'外文著作缺原文書名：「{hit.group(0).strip()[:50]}」'))
    return found


def similar_pairs(texts, threshold=SIMILAR_THRESHOLD):
    """用二字詞 TF-IDF 餘弦相似度找出雷同文章。texts: {名稱: 內文}

    每篇只取權重最高的 TOP_TERMS 個詞，七百多篇約四秒。
    """
    names = sorted(texts)
    grams = []
    for name in names:
        chars = ''.join(CJK.findall(split_refs(texts[name])[0]))
        grams.append(Counter(chars[i:i + 2] for i in range(len(chars) - 1)))
    df = Counter(g for doc in grams for g in doc)
    postings = defaultdict(list)
    pairs = []
    for i, doc in enumerate(grams):
        vec = sorted(((1 + math.log(n)) * math.log(len(names) / df[g]), g)
                     for g, n in doc.items())[-TOP_TERMS:]
        norm = math.sqrt(sum(w * w for w, _ in vec)) or 1.0
        scores = [0.0] * i
        for w, g in vec:
            w /= norm
            for j, wj in postings[g]:
                scores[j] += w * wj
            postings[g].append((i, w))
        pairs += [(s, names[j], names[i]) for j, s in enumerate(scores) if s >= threshold]
    return sorted(pairs, reverse=True)


def case_collisions(paths):
    groups = defaultdict(set)
    for p in paths:
        groups[p.lower()].add(p)
    return [sorted(g) for g in groups.values() if len(g) > 1]


def tracked_files(root=ROOT):
    out = subprocess.run(['git', '-c', 'core.quotepath=off', 'ls-files', '-co', '--exclude-standard'],
                         cwd=root, capture_output=True, text=True)
    return [p for p in out.stdout.splitlines() if (root / p).exists()]


def collect(root=ROOT):
    """回傳 [(規則, 相對路徑, 說明)]。"""
    found = []
    analyses = {}
    for kind, path in content_pages(root):
        if path.name in ('README.md', '00-index.md'):
            continue
        rel = path.relative_to(root).as_posix()
        text = path.read_text(encoding='utf-8')
        if kind == 'analyses':
            analyses[rel] = text
        synthesis = path.parent.name == 'comparisons'
        found += [(rule, rel, msg) for rule, msg in check_page(kind, text, synthesis)]
    for score, a, b in similar_pairs(analyses):
        found.append(('similar', b, f'與 {a} 雷同（相似度 {score:.2f}）'))
    for group in case_collisions(tracked_files(root)):
        found.append(('case', group[0], f'檔名只差大小寫：{"、".join(group)}'))
    return found


def load_baseline(path=BASELINE):
    if not path.exists():
        return set()
    return {tuple(line.split('\t', 1)) for line in path.read_text(encoding='utf-8').splitlines()
            if line and not line.startswith('#')}


def run(err, info=print):
    found = collect()
    baseline = load_baseline()
    if len(baseline) > MAX_BASELINE:
        err(f'quality_baseline.txt 有 {len(baseline)} 筆，超過上限 {MAX_BASELINE}；'
            '請修正頁面，不要把新的問題加進基準線')
    for rule, rel, msg in found:
        if (rule, rel) not in baseline:
            err(f'{rel}: [{rule}] {msg}')
    stale = baseline - {(rule, rel) for rule, rel, _ in found}
    info(f'  [*] {len(baseline) - len(stale)} 個既有缺口暫緩'
         f'{f"，{len(stale)} 筆已修好可移除" if stale else ""}（見 scripts/quality_baseline.txt）')


def write_baseline():
    rows = sorted({(rule, rel) for rule, rel, _ in collect()})
    header = ('# 內容品質基準線 — 導入檢查前就存在的缺口，格式：規則<TAB>路徑\n'
              '# 修好一頁就刪掉那一行，並把 quality_checks.py 的 MAX_BASELINE 調低。\n'
              '# 不可把新頁面加進來；新頁面不合格就要修正或不提交。\n')
    BASELINE.write_text(header + ''.join(f'{r}\t{p}\n' for r, p in rows), encoding='utf-8')
    print(f'已寫入 {len(rows)} 筆；請把 MAX_BASELINE 設為 {len(rows)}')


if __name__ == '__main__':
    if '--write-baseline' in sys.argv[1:]:
        write_baseline()
    else:
        problems = []
        run(problems.append)
        print('\n'.join(problems) or '品質檢查通過')
        sys.exit(1 if problems else 0)
