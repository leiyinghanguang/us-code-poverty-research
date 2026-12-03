#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""把 uscode.house.gov 的 HTML 全文转换为纯文本，按 Title 输出。"""
import os
import re
import html
import sys
from collections import defaultdict

SRC = 'usc_html'
OUT = '美国法典全文'
MAX_FILE_CHARS = 90_000_000  # GitHub 单文件 100MB 上限的安全线

os.makedirs(OUT, exist_ok=True)


def strip_html(s: str) -> str:
    s = re.sub(r'(?is)<!--.*?-->', '', s)
    s = re.sub(r'(?is)<(script|style).*?</\1>', '', s)
    s = re.sub(r'(?i)<br\s*/?>', '\n', s)
    s = re.sub(r'(?i)</(p|div|h[1-6]|tr|li|table|section|title|pre)>', '\n', s)
    s = re.sub(r'(?i)</t[dh]>', ' | ', s)
    s = re.sub(r'(?s)<[^>]+>', '', s)
    s = html.unescape(s)
    s = s.replace('\xa0', ' ')
    s = re.sub(r'[ \t]+', ' ', s)
    s = re.sub(r'\n[ ]*\n[ ]*\n+', '\n\n', s)
    return s.strip()


def decode(raw: bytes) -> str:
    for enc in ('utf-8', 'cp1252', 'latin-1'):
        try:
            return raw.decode(enc)
        except UnicodeDecodeError:
            continue
    return raw.decode('utf-8', errors='replace')


files = []
for root, _dirs, fs in os.walk(SRC):
    for f in fs:
        if f.lower().endswith(('.htm', '.html')):
            files.append(os.path.join(root, f))
files.sort()

groups = defaultdict(list)
for path in files:
    m = re.search(r'usc(\d+)', os.path.basename(path), re.I)
    num = m.group(1) if m else 'XX'
    groups[num].append(path)

total = 0
index = []
for num in sorted(groups):
    bodies = []
    for path in sorted(groups[num]):
        bodies.append(strip_html(decode(open(path, 'rb').read())))
    body = '\n\n'.join(bodies)
    header = (
        '=' * 80 + '\n'
        + f'United States Code — Title {num}\n'
        + 'Source: https://uscode.house.gov/ (Public Law 119-149 release point)\n'
        + 'Public domain. HTML converted to plain text.\n'
        + '=' * 80 + '\n\n'
    )
    text = header + body + '\n'
    if len(text) > MAX_FILE_CHARS:
        part = 1
        for i in range(0, len(text), MAX_FILE_CHARS):
            chunk = text[i:i + MAX_FILE_CHARS]
            name = f'Title-{num}-part{part:02d}.txt'
            with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as fh:
                fh.write(chunk)
            index.append((name, len(chunk)))
            total += len(chunk)
            part += 1
    else:
        name = f'Title-{num}.txt'
        with open(os.path.join(OUT, name), 'w', encoding='utf-8', newline='\n') as fh:
            fh.write(text)
        index.append((name, len(text)))
        total += len(text)
    print(name, len(text), flush=True)

with open(os.path.join(OUT, 'INDEX.md'), 'w', encoding='utf-8', newline='\n') as fh:
    fh.write('# 美国法典全文（U.S. Code, Public Law 119-149）\n\n')
    fh.write(f'总字符数：{total:,}\n\n')
    fh.write('| 文件 | 字符数 |\n|---|---|\n')
    for name, n in index:
        fh.write(f'| {name} | {n:,} |\n')

print('TOTAL', total)
if total < 100_000_000:
    print('WARNING: total chars below 100,000,000', file=sys.stderr)
