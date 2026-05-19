#!/usr/bin/env python3
import re
import sys

with open('设计文档.md', 'r', encoding='utf-8') as f:
    lines = f.readlines()

in_fence = False
fence_start = -1
for i, line in enumerate(lines):
    stripped = line.rstrip('\r\n')
    if re.match(r'^```\w', stripped):
        if not in_fence:
            in_fence = True
            fence_start = i
    elif stripped == '```':
        if in_fence:
            in_fence = False
        else:
            in_fence = True
            fence_start = i
            content = []
            for j in range(i+1, min(i+4, len(lines))):
                cl = lines[j].rstrip('\r\n')
                if cl == '```':
                    break
                content.append(cl)
            preview = content[0][:70] if content else "(empty)"
            print(f"L{i+1}: untagged: {preview}")
