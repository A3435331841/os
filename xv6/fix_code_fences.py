#!/usr/bin/env python3
"""
Clean-slate code fence fixer for the OS kernel design document.
Strips all existing fences, re-detects code blocks, and inserts proper fences.
"""
import re

INPUT_FILE = r'c:/Users/34353/Desktop/os/设计文档.md'


def classify_line(line):
    """Classify a single line. Returns (is_code, lang_hint).
    is_code: True=code, False=prose, None=ambiguous
    """
    stripped = line.strip()

    if not stripped:
        return (None, 'empty')

    # === Markdown structural elements (definitely prose) ===
    if re.match(r'^#{2,6}\s', stripped):
        return (False, 'header')
    if stripped.startswith('---') and all(c in '- ' for c in stripped):
        return (False, 'hr')
    if stripped.startswith('|') and '|' in stripped[1:]:
        return (False, 'table')
    if stripped.startswith('> ') or stripped == '>':
        return (False, 'blockquote')
    # Bullets (but not Makefile *(.xxx) patterns)
    if re.match(r'^[-*]\s', stripped) and not stripped.startswith('*(.'):
        return (False, 'bullet')
    if re.match(r'^\d+\.\s', stripped):
        return (False, 'numlist')
    if stripped.startswith('**'):
        return (False, 'bold')

    # === C code ===
    if stripped.startswith('//'):
        return (True, 'c')
    if re.match(r'^#\s*include\s', stripped):
        return (True, 'c')
    if re.match(r'^#\s*define\s', stripped):
        return (True, 'c')
    if re.match(r'^#\s*(ifdef|ifndef|endif|if |elif|undef|pragma)\b', stripped):
        return (True, 'c')
    # C types + code patterns
    c_types = r'^(void|int|uint64|uint64_t|uint32|uint32_t|uint16_t|uint8_t|char|long|short|size_t|ssize_t|pte_t|pagetable_t|off_t)\s'
    if re.match(c_types, stripped) and any(c in stripped for c in ['(', '{', ';', '=', '->', '*']):
        return (True, 'c')
    if re.match(r'^(struct|enum|typedef|union)\s+\w', stripped):
        return (True, 'c')
    if re.match(r'^(static|extern|const|volatile)\s+', stripped) and any(c in stripped for c in ['(', '{', ';', '=', '*']):
        return (True, 'c')
    c_keywords = ['return ', 'return;', 'if (', 'if(', 'else {', 'else if',
                  '} else', 'for (', 'for(', 'while (', 'while(',
                  'switch (', 'switch(', 'case ', 'break;', 'continue;', 'goto ', 'default:']
    for kw in c_keywords:
        if stripped.startswith(kw):
            return (True, 'c')
    # C-specific brace patterns
    if stripped in ['} else {', '} else', '});', '} else if']:
        return (True, 'c')
    # Plain braces - could be C, LD, JSON, etc.
    if stripped in ['{', '}', '};', '},']:
        return (True, 'code_brace')
    # Indented C code
    if (line.startswith('    ') or line.startswith('\t')):
        if stripped.endswith(';') or stripped.endswith('{') or stripped.endswith('}'):
            if any(c in stripped for c in ['->', '==', '!=', '&&', '||', '(', ')', '=']):
                return (True, 'c')
            for kw in c_keywords:
                if stripped.startswith(kw):
                    return (True, 'c')
            if re.match(c_types, stripped):
                return (True, 'c')
            if re.match(r'^(static|extern|const|volatile)\s', stripped):
                return (True, 'c')
            if re.match(r'^[\w_]+\s*\(', stripped):
                return (True, 'c')
            if re.match(r'^[\w_.>\[\]-]+\s*[+\-*/%&|^]?=', stripped):
                return (True, 'c')
        if any(op in stripped for op in ['->', '!=', '==', '&&', '||', '<<', '>>', '+=', '-=']):
            return (True, 'c')
        for kw in c_keywords:
            if stripped.startswith(kw):
                return (True, 'c')
    # Non-indented function-like
    if re.match(r'^[\w*]+\s+[\w*]+\s*\(', stripped):
        if not any(stripped.startswith(p) for p in ['docker ', 'wget ', 'sudo ', 'cd ', 'make ', 'git ']):
            if any(c in stripped for c in ['{', ';', ')', ',']):
                return (True, 'c')
    # C assignment at start of line
    if re.match(r'^[\w_.>\[\]()-]+\s*[+\-*/%&|^]?=\s*', stripped) and stripped.endswith(';'):
        return (True, 'c')
    if re.match(r'^\*[\w_]+', stripped) and stripped.endswith(';'):
        return (True, 'c')

    # === Assembly ===
    if re.match(r'^\s*\.(section|globl|global|align|text|data|bss|space|byte|word|ascii|string)\b', stripped):
        return (True, 'asm')
    asm_pats = [r'^(la|li|ld|sd|sw|lw|lb|sb)\s', r'^(la|li|ld|sd)\.\w+\s',
                r'^(addi?|subi?|mul|div|rem|and|or|xor|sll|srl|sra)\s',
                r'^(csrr|csrw|csrs|csrc)\w*\s',
                r'^(beq|bne|bge|blt|beqz|bnez)\s',
                r'^(mv|move|jr|jal|jalr|ret|sret|ertn|ecall|fence|dbar|wfi|idle|bl|b)\s',
                r'^_[\w]+:$', r'^\d+:\s']
    for pat in asm_pats:
        if re.match(pat, stripped):
            return (True, 'asm')
    # Indented assembly
    if line.startswith('    '):
        for pat in asm_pats:
            if re.match(pat, stripped):
                return (True, 'asm')

    # === Linker script ===
    if stripped.startswith(('OUTPUT_ARCH(', 'ENTRY(', 'SECTIONS', 'PROVIDE(', '/DISCARD/')):
        return (True, 'ld')
    if re.match(r'^\.(text|rodata|data|bss)\s*:', stripped):
        return (True, 'ld')
    if stripped.startswith(('*(.', '. = ALIGN', '. = 0x', '. = 0X', '_bss_start', '_bss_end')):
        return (True, 'ld')
    # Linker script address assignment: . = 0xADDR;
    if re.match(r'^\.\s*=\s*0x', stripped):
        return (True, 'ld')
    # Linker script wildcard sections: *(section)
    if re.match(r'^\*\s*\(', stripped):
        return (True, 'ld')
    # Linker script symbol definitions: _symbol = expr;
    if re.match(r'^_[\w]+\s*=', stripped):
        return (True, 'ld')
    # Linker script current position: . = ALIGN(...); or . = .;
    if re.match(r'^\.\s*=\s*(ALIGN|\.)', stripped):
        return (True, 'ld')
    if re.match(r'/\*.*\*/', stripped) and not re.match(c_types, stripped):
        # C-style block comment - could be C or LD; don't force a language
        return (True, 'comment')

    # === Makefile ===
    if re.match(r'^[\w_-]+\s*\?=', stripped):
        return (True, 'makefile')
    if re.match(r'^[\w_-]+\s*:=', stripped):
        return (True, 'makefile')
    if stripped.startswith('.PHONY'):
        return (True, 'makefile')
    if re.match(r'^(all|clean|kernel-rv|kernel-la):', stripped):
        return (True, 'makefile')
    if re.match(r'^\$\(', stripped):
        return (True, 'makefile')
    if stripped.startswith(('$(BUILD', '$(wildcard', '$(patsubst')):
        return (True, 'makefile')
    if line.startswith('\t') and stripped.startswith(('$(', '@echo', '@file', 'rm ', '-rm ')):
        return (True, 'makefile')
    # Makefile pattern rules
    if re.match(r'^\$\(BUILD_\w+\)/.*:', stripped):
        return (True, 'makefile')

    # === Makefile/shell indented continuation lines ===
    if line.startswith('    ') and not stripped.endswith(';') and not stripped.endswith('{') and not stripped.endswith('}'):
        # Compiler/linker flags continuation
        if re.match(r'^-[a-zA-Z]', stripped) or re.match(r'^--(enable|disable|prefix|target)', stripped):
            return (True, 'makefile')
        # Makefile variable references
        if stripped.startswith('$('):
            return (True, 'makefile')
        # -I, -D, -m flags
        if re.match(r'^-[IDLWmf]', stripped):
            return (True, 'makefile')

    # === Shell commands ===
    shell_starts = ['docker ', 'wget ', 'sudo ', 'tar ', 'chmod ', 'source ',
                    'apt ', 'apt-get ', './configure', './scripts/', 'pip ',
                    'qemu-system-', 'riscv64-', 'loongarch64-']
    for sp in shell_starts:
        if stripped.startswith(sp):
            return (True, 'bash')
    if stripped.startswith('cd ') and not any(c in stripped for c in ['。', '，', '：', '（']):
        return (True, 'bash')
    if stripped.startswith('make ') and not any(c in stripped for c in ['。', '，', '：', '（', '使']):
        if len(stripped) < 80:
            return (True, 'bash')
    if stripped.startswith('export ') and '=' in stripped:
        return (True, 'bash')
    if stripped.startswith(('echo ', "echo '")) and not any(c in stripped for c in ['。', '，']):
        return (True, 'bash')
    if stripped.startswith(('git clone', 'git checkout', 'git config')):
        return (True, 'bash')
    if stripped.startswith('make --version'):
        return (True, 'bash')
    # Lines ending with \ (continuation) - detect based on content
    if stripped.endswith(' \\') or stripped.endswith('\t\\'):
        rest = stripped.rstrip(' \\').strip()
        if any(rest.startswith(p) for p in ['qemu-', '-', '--', '-v ', '-w ']):
            return (True, 'bash')
        if any(rest.startswith(p) for p in shell_starts):
            return (True, 'bash')
    # Lines that are just flags (continuation of a command)
    if re.match(r'^--?\w', stripped) and not stripped.startswith('--'):
        pass  # Could be many things
    if re.match(r'^-\w+\s', stripped) and not any(c in stripped for c in ['。', '，']):
        # Check if it looks like a shell flag
        if stripped.endswith(' \\') or stripped.endswith('\\'):
            return (True, 'bash')

    # === JSON ===
    if re.match(r'^\s*"[\w$_-]+"\s*:', stripped):
        return (True, 'json')
    if stripped in ['{', '}'] and False:
        pass  # Too ambiguous alone

    # === gitattributes ===
    if re.match(r'^\*\s+text=', stripped):
        return (True, 'gitattr')
    if re.match(r'^\*\.\w+\s+(text|binary)\b', stripped):
        return (True, 'gitattr')
    if re.match(r'^Makefile\s+text\b', stripped):
        return (True, 'gitattr')

    # === ASCII art ===
    box_chars = set('┌─┐│└┘├┤═║╔╗╚╝╠╣╦╩╬┬┴┼')
    if sum(1 for c in stripped if c in box_chars) >= 3:
        return (True, 'ascii')

    # === Directory tree ===
    if '├──' in stripped or '└──' in stripped or '├─→' in stripped or '└─→' in stripped:
        return (True, 'tree')
    if stripped.startswith('│') or stripped == '│':
        return (True, 'tree')
    # Project root directory line (e.g., "OSKernel2026-洗剪吹/")
    if stripped.endswith('/') and not any(c in stripped for c in [' ', '。', '，']) and len(stripped) < 60:
        return (True, 'tree')

    # === Prose detection ===
    chinese_count = len(re.findall(r'[一-鿿]', stripped))
    # Don't classify # lines as prose - they might be code comments
    if chinese_count > 3 and not stripped.startswith('//') and not re.match(r'^#\s', stripped):
        return (False, 'prose')
    # English sentences
    if re.match(r'^[A-Z][a-z]+\s', stripped) and '.' in stripped and len(stripped) > 40:
        if not any(c in stripped for c in ['{', '}', ';', '->', '==', '!=']):
            return (False, 'prose')

    # Single # line - resolve by context later
    if re.match(r'^#\s', stripped):
        return (None, 'hash_comment')

    return (None, 'unknown')


def get_block_lang(classifications):
    """Determine the language tag for a code block based on its line classifications."""
    lang_counts = {}
    for is_code, hint in classifications:
        if is_code and hint not in ('empty', 'unknown', 'hash_comment', 'ascii', 'tree', 'gitattr', 'comment', 'code_brace'):
            lang_counts[hint] = lang_counts.get(hint, 0) + 1

    if not lang_counts:
        for is_code, hint in classifications:
            if hint in ('ascii', 'tree', 'gitattr'):
                return ''
        return ''

    # Use majority vote, with priority only as tiebreaker
    max_count = max(lang_counts.values())
    top_langs = [lang for lang, count in lang_counts.items() if count == max_count]
    if len(top_langs) == 1:
        return top_langs[0]
    priority = ['c', 'asm', 'makefile', 'bash', 'json', 'ld', 'markdown']
    for p in priority:
        if p in top_langs:
            return p
    return top_langs[0]


def process_document(lines):
    """Process: classify lines, build code blocks, insert fences."""
    n = len(lines)

    # Classify each line individually
    classifications = [classify_line(line) for line in lines]

    # Two-pass context resolution for ambiguous lines
    # Pass 1: Resolve hash_comment and unknown lines using wide context
    for iteration in range(3):  # Multiple passes for propagation
        changed = False
        for i in range(n):
            is_code, hint = classifications[i]
            if is_code is not None:
                continue  # Already resolved

            # Look for nearest code classification in neighborhood
            search_range = 8
            prev_code_lang = None
            next_code_lang = None

            for j in range(i-1, max(-1, i - search_range - 1), -1):
                pc, ph = classifications[j]
                if pc is True:
                    prev_code_lang = ph
                    break
                elif pc is False:
                    break

            for j in range(i+1, min(n, i + search_range + 1)):
                nc, nh = classifications[j]
                if nc is True:
                    next_code_lang = nh
                    break
                elif nc is False:
                    break

            if hint == 'hash_comment':
                stripped = lines[i].strip()
                # If surrounded by code on both sides, it's a code comment
                if prev_code_lang and next_code_lang:
                    # Use the dominant language
                    lang = prev_code_lang if prev_code_lang == next_code_lang else prev_code_lang
                    classifications[i] = (True, lang)
                    changed = True
                elif prev_code_lang and prev_code_lang in ('makefile', 'bash'):
                    classifications[i] = (True, prev_code_lang)
                    changed = True
                elif next_code_lang and next_code_lang in ('makefile', 'bash'):
                    classifications[i] = (True, next_code_lang)
                    changed = True
                else:
                    # Standalone # line - treat as prose header
                    classifications[i] = (False, 'header')
                    changed = True

            elif hint == 'unknown':
                stripped = lines[i].strip()
                # Indented continuation lines
                if (lines[i].startswith('    ') or lines[i].startswith('\t')):
                    if prev_code_lang:
                        classifications[i] = (True, prev_code_lang)
                        changed = True
                # Lines ending with \ (continuation)
                elif stripped.endswith('\\'):
                    if prev_code_lang:
                        classifications[i] = (True, prev_code_lang)
                        changed = True
                    elif next_code_lang:
                        classifications[i] = (True, next_code_lang)
                        changed = True
                # Lines that are part of shell flag sequences
                elif re.match(r'^--?\w', stripped):
                    if prev_code_lang in ('bash', 'makefile'):
                        classifications[i] = (True, prev_code_lang)
                        changed = True
                # Short lines between code blocks
                elif prev_code_lang and next_code_lang and prev_code_lang == next_code_lang:
                    # Check if the gap is small
                    classifications[i] = (True, prev_code_lang)
                    changed = True
                else:
                    # Default to prose
                    classifications[i] = (False, 'prose')
                    changed = True

        if not changed:
            break

    # Remaining unresolved → prose
    for i in range(n):
        is_code, hint = classifications[i]
        if is_code is None and hint not in ('empty',):
            classifications[i] = (False, 'prose')

    # Build output with fences
    result = []
    i = 0

    while i < n:
        is_code, hint = classifications[i]

        if is_code:
            # Collect consecutive code lines
            block_start = i
            block_lines = []
            block_classes = []
            j = i
            trailing_empties = 0

            while j < n:
                jc, jh = classifications[j]

                if jc is True:
                    # Add any buffered empties
                    while trailing_empties > 0:
                        block_lines.append('')
                        block_classes.append((None, 'empty'))
                        trailing_empties -= 1
                    block_lines.append(lines[j])
                    block_classes.append(classifications[j])
                    j += 1
                elif jh == 'empty':
                    trailing_empties += 1
                    j += 1
                    if trailing_empties > 2:
                        break
                else:
                    break

            if block_lines and len(block_lines) >= 2:
                lang = get_block_lang(block_classes)
                # Ensure blank line before fence
                if result and result[-1].strip() != '':
                    result.append('')
                result.append(f'```{lang}')
                result.extend(block_lines)
                result.append('```')
                result.append('')
            elif block_lines:
                # Single-line code block - just add as-is without fence
                result.extend(block_lines)
                result.append('')

                # Skip trailing empties (already added one blank)
                while j < n and classifications[j][1] == 'empty':
                    j += 1

                i = j
            else:
                result.append(lines[i])
                i += 1
        else:
            result.append(lines[i])
            i += 1

    # Clean up multiple consecutive blank lines
    cleaned = []
    prev_blank = False
    for line in result:
        if line.strip() == '':
            if prev_blank:
                continue
            prev_blank = True
        else:
            prev_blank = False
        cleaned.append(line)

    return cleaned


def main():
    with open(INPUT_FILE, 'r', encoding='utf-8') as f:
        content = f.read()

    if '\r\n' in content:
        line_ending = '\r\n'
    else:
        line_ending = '\n'

    content = content.replace('\r\n', '\n')
    lines = content.split('\n')
    print(f"Read {len(lines)} lines")

    # Strip ALL existing code fences
    clean_lines = []
    for line in lines:
        stripped = line.strip()
        if re.match(r'^```\w*$', stripped):
            continue
        clean_lines.append(line)

    print(f"After stripping fences: {len(clean_lines)} lines (removed {len(lines) - len(clean_lines)})")

    # Re-process
    result = process_document(clean_lines)
    print(f"After processing: {len(result)} lines")

    output = line_ending.join(result)
    with open(INPUT_FILE, 'w', encoding='utf-8') as f:
        f.write(output)
    print("Done!")


if __name__ == '__main__':
    main()
