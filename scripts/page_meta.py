#!/usr/bin/env python3
"""內容頁的 frontmatter、分層與共用常數。規則見 docs/content-quality/plan.md。"""

import datetime
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

SUBDIR_TYPES = {'gods': 'god', 'stories': 'story', 'comparisons': 'comparison'}
SYNTHESIS_TYPES = {'analysis', 'comparison'}
VERIFICATIONS = ('unverified', 'suspect', 'partial', 'reviewed')
DATED = ('partial', 'reviewed')
FIELDS = ('type', 'culture', 'layer', 'verification', 'verified_on')
SKIP_NAMES = ('README.md', '00-index.md')

NOTICE_UNVERIFIED = '> **AI 彙整發想：** 本文由 AI 模型歸納撰寫，未經來源查證，不是學術文獻。'
NOTICE_CHECKED = '> **AI 彙整發想：** 本文由 AI 模型歸納撰寫，書目曾經核對，論點不是學術定論。'
NOTICES = (NOTICE_UNVERIFIED, NOTICE_CHECKED)

UNVERIFIED_HEADING = '延伸閱讀（AI 列出，未查證）'
# 舊書目標題與發想層的未查證標題都認得；group(1) 是標題文字
REF_HEADING = re.compile(
    r'^#{2,4}\s*(參考文獻|參考來源|參考資料|References|Sources|Bibliography|'
    + re.escape(UNVERIFIED_HEADING) + r')\s*$', re.M)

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


def h1(text):
    """第一個 H1 的文字；沒有時回傳空字串。"""
    m = re.search(r'^#[ \t]+(.+?)[ \t\r]*$', split_frontmatter(text)[1], re.M)
    return m.group(1) if m else ''


def plain_body(text):
    """去掉 frontmatter 與提示行。"""
    body = split_frontmatter(text)[1]
    return '\n'.join(line for line in body.split('\n') if line.rstrip() not in NOTICES)


def validate(rel, text):
    """回傳內容頁的 frontmatter 與提示行問題清單。"""
    info = page_info(rel)
    block, body = split_frontmatter(text)
    if not block:
        return ['缺少 frontmatter']
    meta = parse(text)[0]
    problems = []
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
        if len(lines) < 2 or not lines[0].startswith('# ') or lines[1] not in NOTICES:
            problems.append('發想層的 H1 下方要有「AI 彙整發想」提示行')
    return problems


def _is_date(value):
    if not value or not re.fullmatch(r'\d{4}-\d{2}-\d{2}', value):
        return False
    try:
        datetime.date.fromisoformat(value)
    except ValueError:
        return False
    return True
