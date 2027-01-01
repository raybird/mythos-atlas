#!/usr/bin/env python3
"""內容頁的 frontmatter、分層與共用常數。規則見 docs/content-quality/plan.md。"""

import datetime
import posixpath
import re
from pathlib import Path
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parent.parent

SUBDIR_TYPES = {'gods': 'god', 'stories': 'story', 'comparisons': 'comparison'}
SYNTHESIS_TYPES = {'analysis', 'comparison'}
VERIFICATIONS = ('unverified', 'suspect', 'partial', 'reviewed')
DATED = ('partial', 'reviewed')
FIELDS = ('type', 'culture', 'layer', 'verification', 'verified_on')
SKIP_NAMES = ('README.md', '00-index.md')

NOTICE = '> **AI 彙整發想：** 本文由 AI 模型歸納撰寫，未經來源查證，不是學術文獻。'

UNVERIFIED_HEADING = '延伸閱讀（AI 列出，未查證）'
# 舊書目標題與發想層的未查證標題都認得；group(1) 是標題文字
REF_HEADING = re.compile(
    r'^#{2,4}\s*(參考文獻|參考來源|參考資料|References|Sources|Bibliography|'
    + re.escape(UNVERIFIED_HEADING) + r')\s*$', re.M)

# Markdown 行內連結；目的地可含一層成對括號
MD_LINK = re.compile(r'\[([^\]]*)\]\(((?:[^()\n]|\([^()\n]*\))+)\)')

# 參照式連結：定義 `[id]: 目的地`；使用 `[文字][id]`、`[id][]`、`[id]`
LINK_DEF = re.compile(r'^ {0,3}\[([^\[\]\n]+)\]:[ \t]*(<[^<>\n]*>|\S+).*$', re.M)
LINK_REF = re.compile(r'\[([^\[\]]+)\](?:\[([^\[\]]*)\])?')

FRONTMATTER = re.compile(r'\A---[ \t]*\r?\n((?:(?!---[ \t]*\r?$)[^\n]*\n)*?)---[ \t]*(?:\r?\n|\Z)', re.M)


def split_frontmatter(text):
    """回傳 (frontmatter 原文區塊, 本文)；兩者相接就是原文。沒有時區塊為空字串。"""
    m = FRONTMATTER.match(text)
    if not m or not re.match(r'[A-Za-z_]+:', m.group(1)):
        return '', text
    return m.group(0), text[m.end():]


def parse(text):
    """回傳 (meta, 本文)。"""
    block, body = split_frontmatter(text)
    meta = {}
    for line in block.splitlines()[1:-1]:
        key, sep, value = line.partition(':')
        if sep:
            meta[key.strip()] = value.strip()
    return meta, body


def page_info(rel):
    """由相對路徑推得 {type, culture, layer}；不是內容頁回傳 None。culture 只在 cultures/ 下有。"""
    parts = Path(rel).parts
    if not parts or not parts[-1].endswith('.md') or parts[-1] in SKIP_NAMES:
        return None
    culture = None
    if len(parts) == 2 and parts[0] in ('analyses', 'themes'):
        kind = 'analysis' if parts[0] == 'analyses' else 'theme'
    elif len(parts) == 3 and parts[0] == 'cultures' and parts[2] == 'index.md':
        kind, culture = 'culture', parts[1]
    elif len(parts) == 4 and parts[0] == 'cultures' and parts[2] in SUBDIR_TYPES:
        kind, culture = SUBDIR_TYPES[parts[2]], parts[1]
    else:
        return None
    info = {'type': kind}
    if culture:
        info['culture'] = culture
    info['layer'] = 'synthesis' if kind in SYNTHESIS_TYPES else 'sourced'
    return info


def content_pages(root=ROOT):
    """全部內容頁的相對路徑（posix），已排序。"""
    found = []
    for top in ('analyses', 'themes', 'cultures'):
        for path in (Path(root) / top).rglob('*.md'):
            rel = path.relative_to(root).as_posix()
            if page_info(rel):
                found.append(rel)
    return sorted(found)


def h1_match(text):
    """本文第一個非空行若是 H1 就回傳比對結果（位置相對於全文），否則 None。

    只認這一行，程式碼範例裡的 `#` 不會被當成標題；縮排 4 格以上或用 tab 的是程式碼。
    """
    start = len(split_frontmatter(text)[0])
    return re.compile(r'(?:[ \t]*\r?\n)* {0,3}#[ \t]+([^\r\n]*[^ \t\r\n])[ \t]*(?=\r?\n|\Z)').match(text, start)


def h1(text):
    """H1 的文字；第一個非空行不是 H1 時回傳空字串。"""
    m = h1_match(text)
    return m.group(1) if m else ''


def plain_body(text):
    """去掉 frontmatter 與提示行。"""
    body = split_frontmatter(text)[1]
    return '\n'.join(line for line in body.split('\n') if line.rstrip() != NOTICE)


def ref_sections(body):
    """每個書目區塊的內容：標題下到同級或更高級標題之前。"""
    for mark in REF_HEADING.finditer(body):
        level = len(mark.group(0)) - len(mark.group(0).lstrip('#'))
        rest = body[mark.end():]
        end = re.search(rf'^#{{1,{level}}}[ \t]', rest, re.M)
        yield rest[:end.start()] if end else rest


def synthesis_sources(rel, body):
    """書目區塊中指向發想層的站內連結（行內與參照式）。"""
    definitions = {}
    for m in LINK_DEF.finditer(body):
        definitions.setdefault(m.group(1).strip().casefold(), m.group(2))
    targets = []
    for section in ref_sections(body):
        targets += [m.group(2) for m in MD_LINK.finditer(section)]
        for m in LINK_REF.finditer(LINK_DEF.sub('', MD_LINK.sub('', section))):
            key = (m.group(2) or m.group(1)).strip().casefold()
            if key in definitions:
                targets.append(definitions[key])
    return [t for t in targets if _is_synthesis_link(rel, t)]


def _is_synthesis_link(rel, destination):
    target = unquote(destination.split('#')[0].split('?')[0].strip().strip('<>'))
    if '://' in target:
        return False
    parts = posixpath.normpath(posixpath.join(posixpath.dirname(rel), target)).split('/')
    return 'analyses' in parts or 'comparisons' in parts


def validate(rel, text):
    """回傳內容頁的問題清單：檔名、frontmatter、H1、提示行、書目。"""
    info = page_info(rel)
    block, body = split_frontmatter(text)
    problems = []
    if '|' in rel:
        problems.append('檔名不可含直線符號「|」，索引表格會被切開')
    if not block:
        return problems + ['缺少 frontmatter']
    meta = parse(text)[0]
    if not h1_match(text):
        problems.append('frontmatter 之後的第一個非空行必須是 H1')
    keys = [line.partition(':')[0].strip() for line in block.splitlines()[1:-1] if line.strip()]
    for key in sorted(set(keys)):
        if key not in FIELDS:
            problems.append(f'frontmatter 有未定義的欄位 {key}')
        elif keys.count(key) > 1:
            problems.append(f'frontmatter 欄位 {key} 重複')
    if split_frontmatter(body.lstrip())[0]:
        problems.append('frontmatter 重複')
    for key in ('type', 'culture', 'layer'):
        if meta.get(key) != info.get(key):
            problems.append(f'{key} 應為 {info.get(key) or "（不填）"}，實際是 {meta.get(key) or "（缺）"}')
    status = meta.get('verification')
    if info['layer'] == 'synthesis':
        if 'verification' in meta:
            problems.append('發想層不填 verification')
    elif status not in VERIFICATIONS:
        problems.append(f'verification 須為 {"／".join(VERIFICATIONS)}，實際是 {status or "（缺）"}')
    date = meta.get('verified_on')
    if info['layer'] == 'sourced' and status in DATED:
        if not _is_date(date):
            problems.append(f'{status} 必須有 verified_on（YYYY-MM-DD）')
    elif 'verified_on' in meta:
        problems.append('只有 partial、reviewed 能填 verified_on')
    if info['layer'] == 'synthesis':
        lines = [line.rstrip() for line in body.split('\n') if line.strip()]
        if len(lines) < 2 or lines[1] != NOTICE:
            problems.append('發想層的 H1 下方要有「AI 彙整發想」提示行')
        for m in REF_HEADING.finditer(body):
            if m.group(1) != UNVERIFIED_HEADING:
                problems.append(f'發想層的書目標題要用「{UNVERIFIED_HEADING}」，不能用「{m.group(1)}」')
    else:
        for target in synthesis_sources(rel, body):
            problems.append(f'書目區塊不可引用發想層頁面：{target}')
    return problems


def _is_date(value):
    if not value or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True
