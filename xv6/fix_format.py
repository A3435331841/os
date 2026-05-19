#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Fix formatting issues in 设计文档.md"""

import re

filepath = r'c:\Users\34353\Desktop\os\设计文档.md'

with open(filepath, 'r', encoding='utf-8') as f:
    content = f.read()

lines = content.split('\n')
result = []
i = 0


def is_tab_table_line(line):
    """Check if a line is a broken tab-separated table row"""
    return '\t' in line and line.strip().startswith('|')


def fix_tab_table_line(line):
    """Fix a tab-separated table line by replacing tabs with proper pipe separators"""
    # Remove trailing |  |  | patterns (extra empty columns)
    line = re.sub(r'(\|  )+\s*$', '', line.rstrip())
    # Also remove trailing single pipes with spaces
    line = re.sub(r'\|\s*$', '', line.rstrip())

    # Split by the leading pipe, then by tabs
    stripped = line.strip()
    if stripped.startswith('|'):
        stripped = stripped[1:]  # Remove leading pipe

    # Split by tabs
    parts = [p.strip() for p in stripped.split('\t')]

    # Rebuild as proper markdown table
    return '| ' + ' | '.join(parts) + ' |'


def is_separator_line(line):
    """Check if line is a table separator like | --- | --- |"""
    return bool(re.match(r'^\s*\|[\s\-:|]+\|\s*$', line))


def count_columns(line):
    """Count columns in a markdown table line"""
    return line.count('|') - 1  # subtract 1 because there's one more pipe than columns


def make_separator(ncols):
    """Create a proper separator line for ncols columns"""
    return '| ' + ' | '.join(['---'] * ncols) + ' |'


def is_ascii_art(line):
    """Check if a line looks like ASCII art (box drawing characters)"""
    art_chars = set('┌─┐│└┘├┤┬┴┼═║╔╗╚╝╠╣╦╩╬▼▲►◄')
    return any(c in art_chars for c in line)


# Process lines
i = 0
while i < len(lines):
    line = lines[i]

    # ============================================================
    # Fix 1: Tab-separated table lines
    # ============================================================
    if is_tab_table_line(line):
        # Collect all consecutive tab-table lines
        table_block = []
        while i < len(lines) and (is_tab_table_line(lines[i]) or is_separator_line(lines[i])):
            table_block.append(lines[i])
            i += 1

        # Fix each line
        fixed_lines = []
        for tl in table_block:
            if is_separator_line(tl):
                fixed_lines.append(tl)  # Keep separators as-is for now
            else:
                fixed_lines.append(fix_tab_table_line(tl))

        # Now ensure separator lines match column count
        if fixed_lines:
            # Find the max column count
            max_cols = 0
            for fl in fixed_lines:
                if not is_separator_line(fl):
                    cols = fl.count('|') - 1
                    if cols > max_cols:
                        max_cols = cols

            # Fix separator lines to match
            new_fixed = []
            for fl in fixed_lines:
                if is_separator_line(fl):
                    new_fixed.append(make_separator(max_cols))
                else:
                    # Pad lines with fewer columns
                    cols = fl.count('|') - 1
                    if cols < max_cols:
                        fl = fl.rstrip(' |') + (' |' * (max_cols - cols)) + ' |'
                    new_fixed.append(fl)
            fixed_lines = new_fixed

        result.extend(fixed_lines)
        continue

    # ============================================================
    # Fix 2: Tab-only table lines (no pipes, just tab-separated headers+data)
    # These appear in sections like 4.3.1, 4.3.3, etc.
    # Pattern: line with tabs but no pipes, not in a code block
    # ============================================================
    # Check for tab-separated table without pipes (like lines 1421, 1988, 2218, etc.)
    if '\t' in line and not line.strip().startswith('|') and not line.strip().startswith('#'):
        # Check if this looks like a table row (has multiple tab-separated fields)
        parts = [p.strip() for p in line.split('\t') if p.strip()]
        if len(parts) >= 3 and not line.strip().startswith('```') and not line.strip().startswith('//') and not line.strip().startswith('*') and not line.strip().startswith('-'):
            # Check if previous line is also a tab-table or if this is a header
            # Look ahead to see if next line is also tab-separated
            is_table_context = False
            if i > 0 and ('\t' in lines[i-1] and len([p for p in lines[i-1].split('\t') if p.strip()]) >= 3):
                is_table_context = True
            if i < len(lines) - 1 and ('\t' in lines[i+1] and len([p for p in lines[i+1].split('\t') if p.strip()]) >= 3):
                is_table_context = True
            # Also check for separator line after
            if i < len(lines) - 1 and is_separator_line(lines[i+1]):
                is_table_context = True

            if is_table_context:
                # Collect the table block
                table_start = i
                table_block = []
                while i < len(lines):
                    cl = lines[i]
                    cl_parts = [p.strip() for p in cl.split('\t') if p.strip()]
                    if is_separator_line(cl):
                        table_block.append(('sep', cl))
                        i += 1
                    elif '\t' in cl and len(cl_parts) >= 2 and not cl.strip().startswith('```'):
                        table_block.append(('data', cl))
                        i += 1
                    elif cl.strip() == '':
                        break
                    else:
                        break

                # Convert to proper table
                if table_block:
                    max_cols = 0
                    for btype, bl in table_block:
                        if btype == 'data':
                            parts = [p.strip() for p in bl.split('\t')]
                            parts = [p for p in parts if p]  # Remove empty
                            if len(parts) > max_cols:
                                max_cols = len(parts)

                    has_separator = any(bt == 'sep' for bt, _ in table_block)

                    for idx, (btype, bl) in enumerate(table_block):
                        if btype == 'sep':
                            result.append(make_separator(max_cols))
                        else:
                            parts = [p.strip() for p in bl.split('\t')]
                            parts = [p for p in parts if p]
                            # Pad to max_cols
                            while len(parts) < max_cols:
                                parts.append('')
                            result.append('| ' + ' | '.join(parts) + ' |')
                            # If this is the first data row and no separator follows
                            if idx == 0 and not has_separator:
                                if idx + 1 < len(table_block) and table_block[idx+1][0] != 'sep':
                                    result.append(make_separator(max_cols))
                continue

    result.append(line)
    i += 1

# Join back
new_content = '\n'.join(result)

# ============================================================
# Fix 3: Wrap ASCII art diagrams in code fences
# ============================================================
# Find blocks of ASCII art (lines with box-drawing chars) that aren't in code fences

def wrap_ascii_art(text):
    """Find ASCII art blocks and wrap them in code fences"""
    lines = text.split('\n')
    result = []
    i = 0
    in_code_fence = False

    while i < len(lines):
        line = lines[i]

        # Track code fences
        if line.strip().startswith('```'):
            in_code_fence = not in_code_fence
            result.append(line)
            i += 1
            continue

        if in_code_fence:
            result.append(line)
            i += 1
            continue

        # Check for ASCII art
        art_chars = set('┌─┐│└┘├┤┬┴┼═║╔╗╚╝╠╣╦╩╬▼▲►◄')
        if any(c in art_chars for c in line):
            # Collect consecutive ASCII art lines
            art_block = []
            while i < len(lines) and (any(c in art_chars for c in lines[i]) or (lines[i].strip() and not lines[i].strip().startswith('#') and not lines[i].strip().startswith('|') and '─' not in lines[i] and '│' not in lines[i] and len(art_block) > 0 and i < len(lines) - 1 and any(c in art_chars for c in lines[i+1]))):
                art_block.append(lines[i])
                i += 1

            # Actually, let's be simpler - just collect lines with art chars
            # and adjacent non-empty lines that are clearly part of the diagram
            result.append('```')
            result.extend(art_block)
            result.append('```')
            continue

        result.append(line)
        i += 1

    return '\n'.join(result)

new_content = wrap_ascii_art(new_content)

# ============================================================
# Fix 4: Fix list items without proper bullets
# ============================================================
# Pattern: lines that are clearly list items but lack - or * prefix
# These occur in specific sections - we need to be careful not to break code

# Fix specific known sections:

# Section 1.1.2 core goals (lines ~91-100)
replacements = [
    # Core goals - add bullets
    ('核心目标：\n功能完备性：', '**核心目标：**\n\n- **功能完备性：**'),
    ('双架构支持： 在同一套代码库中', '- **双架构支持：** 在同一套代码库中'),
    ('工程质量： 代码结构清晰', '- **工程质量：** 代码结构清晰'),
    ('创新贡献： 在 xv6 简洁的', '- **创新贡献：** 在 xv6 简洁的'),
    ('项目的非目标（明确范围边界）：\n不追求实现完整', '**项目的非目标（明确范围边界）：**\n\n- 不追求实现完整'),
    ('不追求支持动态链接（', '- 不追求支持动态链接（'),
    ('不追求网络功能完备性（', '- 不追求网络功能完备性（'),
    ('不追求实时性或极致性能优化。', '- 不追求实时性或极致性能优化。'),

    # Section 2.1.1 reasons for monolithic kernel
    ('选择宏内核而非微内核的原因：\nxv6 原始就是', '**选择宏内核而非微内核的原因：**\n\n- xv6 原始就是'),
    ('宏内核的系统调用路径短', '- 宏内核的系统调用路径短'),
    ('比赛测试关注功能正确性而非架构先进性', '- 比赛测试关注功能正确性而非架构先进性'),
    ('系统层次结构：\n┌', '**系统层次结构：**\n\n```\n┌'),

    # Section 2.1.2 module descriptions - add bold + bullets
    ('模块一：硬件抽象层（HAL）\n职责：', '**模块一：硬件抽象层（HAL）**\n\n- **职责：**'),
    ('接口： 控制台 I/O', '- **接口：** 控制台 I/O'),
    ('设计原则： HAL 以上的所有代码', '- **设计原则：** HAL 以上的所有代码'),
    ('改造程度： 全新设计（xv6 原始无此层）。', '- **改造程度：** 全新设计（xv6 原始无此层）。'),

    ('模块二：内存管理\n职责：', '**模块二：内存管理**\n\n- **职责：**'),
    ('核心增强： 写时复制（CoW）', '- **核心增强：** 写时复制（CoW）'),
    ('改造程度： 大幅改造（保留 xv6 物理页分配器基本框架', '- **改造程度：** 大幅改造（保留 xv6 物理页分配器基本框架'),

    ('模块三：进程与线程管理\n职责：', '**模块三：进程与线程管理**\n\n- **职责：**'),
    ('核心增强： clone 系统调用', '- **核心增强：** clone 系统调用'),
    ('改造程度： 大幅改造（保留 xv6 进程状态机框架', '- **改造程度：** 大幅改造（保留 xv6 进程状态机框架'),

    ('模块四：调度器\n职责：', '**模块四：调度器**\n\n- **职责：**'),
    ('核心增强： 从简单轮转升级为', '- **核心增强：** 从简单轮转升级为'),
    ('改造程度： 重写（xv6 原始调度器过于简单）。', '- **改造程度：** 重写（xv6 原始调度器过于简单）。'),

    ('模块五：文件系统\n职责：', '**模块五：文件系统**\n\n- **职责：**'),
    ('核心增强： VFS 框架、EXT4 读取驱动', '- **核心增强：** VFS 框架、EXT4 读取驱动'),
    ('改造程度： 大部分重写（xv6fs 的简单结构', '- **改造程度：** 大部分重写（xv6fs 的简单结构'),

    ('模块六：信号处理\n职责：', '**模块六：信号处理**\n\n- **职责：**'),
    ('核心增强： 完整的信号生命周期管理。', '- **核心增强：** 完整的信号生命周期管理。'),
    ('改造程度： 全新实现（xv6 无信号机制）。', '- **改造程度：** 全新实现（xv6 无信号机制）。'),

    ('模块七：系统调用接口\n职责：', '**模块七：系统调用接口**\n\n- **职责：**'),
    ('核心增强： 采用 Linux 系统调用编号', '- **核心增强：** 采用 Linux 系统调用编号'),
    ('改造程度： 完全重做（xv6 使用自定义系统调用编号', '- **改造程度：** 完全重做（xv6 使用自定义系统调用编号'),

    ('模块八：设备驱动\n职责：', '**模块八：设备驱动**\n\n- **职责：**'),
    ('核心增强： VirtIO PCI 支持（LoongArch）', '- **核心增强：** VirtIO PCI 支持（LoongArch）'),
    ('改造程度： 大幅扩展（xv6 仅有 VirtIO MMIO 驱动', '- **改造程度：** 大幅扩展（xv6 仅有 VirtIO MMIO 驱动'),

    # Section 1.2.1 reasons for xv6
    ('选择 xv6 的核心理由：\n（1）', '**选择 xv6 的核心理由：**\n\n**（1）**'),
    ('（2）代码量小——理解全貌后精准改造', '**（2）代码量小——理解全貌后精准改造**'),
    ('（3）生态成熟——学习资料丰富，有先例可循', '**（3）生态成熟——学习资料丰富，有先例可循**'),
    ('（4）改造空间大——每一项增强都是明确的自研贡献', '**（4）改造空间大——每一项增强都是明确的自研贡献**'),

    # Section 2.2.2 design principles
    ('原则一：架构隔离\n所有', '**原则一：架构隔离**\n\n所有'),
    ('原则二：头文件集中\n所有', '**原则二：头文件集中**\n\n所有'),
    ('原则三：命名规范\n全局函数', '**原则三：命名规范**\n\n- **全局函数：**'),
    ('静态函数：不强制前缀', '- **静态函数：** 不强制前缀'),
    ('全局变量：尽量避免', '- **全局变量：** 尽量避免'),
    ('系统调用实现函数：sys_调用名', '- **系统调用实现函数：** sys_调用名'),
    ('HAL 接口函数：hal_动词_名词', '- **HAL 接口函数：** hal_动词_名词'),
    ('架构实现函数：arch_动词_名词', '- **架构实现函数：** arch_动词_名词'),

    # AI usage principles
    ('使用原则：\nAI 工具仅作为辅助', '**使用原则：**\n\n- AI 工具仅作为辅助'),
    ('所有 AI 辅助生成的内容，团队成员必须完全理解', '- 所有 AI 辅助生成的内容，团队成员必须完全理解'),
    ('重要的 AI 交互记录保存在', '- 重要的 AI 交互记录保存在'),
    ('答辩时能对任何一段代码解释', '- 答辩时能对任何一段代码解释'),

    # Build system constraints
    ('make all 必须在仓库根目录生成', '- `make all` 必须在仓库根目录生成'),
    ('构建过程中不得有任何网络下载行为', '- 构建过程中不得有任何网络下载行为'),
    ('不依赖任何隐藏目录（评测时', '- 不依赖任何隐藏目录（评测时'),
    ('构建时间应尽可能短（评测有总时间限制）。', '- 构建时间应尽可能短（评测有总时间限制）。'),

    # HAL design principles (section 4.2.1)
    ('设计原则：\n接口最小化：', '**设计原则：**\n\n- **接口最小化：**'),
    ('零成本抽象： HAL 函数大多数通过链接时多态实现', '- **零成本抽象：** HAL 函数大多数通过链接时多态实现'),
    ('单向依赖： 公共代码依赖 HAL 接口', '- **单向依赖：** 公共代码依赖 HAL 接口'),
    ('无全局状态泄露： HAL 的内部状态', '- **无全局状态泄露：** HAL 的内部状态'),

    # Offline build guarantees
    ('无在线下载： Makefile 中不得有', '- **无在线下载：** Makefile 中不得有'),
    ('所有依赖源码包含： 如果集成第三方库', '- **所有依赖源码包含：** 如果集成第三方库'),
    ('无隐藏目录依赖： 评测系统会过滤', '- **无隐藏目录依赖：** 评测系统会过滤'),

    # LoongArch boot differences
    ('LoongArch 的启动流程与 RISC-V 有显著差异，主要体现在：\n无 OpenSBI 等中间固件。', 'LoongArch 的启动流程与 RISC-V 有显著差异，主要体现在：\n\n- **无 OpenSBI 等中间固件。**'),
    ('使用 DMW（Direct Mapping Window）实现早期内存访问。', '- **使用 DMW（Direct Mapping Window）实现早期内存访问。**'),
    ('中断机制完全不同。 使用 CSR 寄存器组', '- **中断机制完全不同。** 使用 CSR 寄存器组'),
    ('页表格式不同。 使用软件管理的 TLB', '- **页表格式不同。** 使用软件管理的 TLB'),
    ('设备总线不同。 VirtIO 设备通过 PCI 总线连接', '- **设备总线不同。** VirtIO 设备通过 PCI 总线连接'),

    # QEMU LoongArch firmware behavior items
    ('QEMU LoongArch virt 机器在启动时：\n将内核 ELF 加载到内存中。', 'QEMU LoongArch virt 机器在启动时：\n\n1. 将内核 ELF 加载到内存中。'),
    ('设置初始 CSR 寄存器（CRMD 设置为 PLV0', '2. 设置初始 CSR 寄存器（CRMD 设置为 PLV0'),
    ('配置 DMW0 和 DMW1 寄存器，建立直接映射窗口。', '3. 配置 DMW0 和 DMW1 寄存器，建立直接映射窗口。'),
    ('跳转到内核 ELF 的入口地址。', '4. 跳转到内核 ELF 的入口地址。'),
    ('a0 中可能传递启动参数（具体依 QEMU 版本而定）。', '5. `a0` 中可能传递启动参数（具体依 QEMU 版本而定）。'),

    # Key boot design points
    ('关键设计：\n每个 Hart（硬件线程）有独立的启动栈', '**关键设计：**\n\n- 每个 Hart（硬件线程）有独立的启动栈'),
    ('仅 Hart 0 作为 Boot Hart 执行完整初始化', '- 仅 Hart 0 作为 Boot Hart 执行完整初始化'),
    ('DTB 地址被传递给 main()，后续用于设备发现。', '- DTB 地址被传递给 `main()`，后续用于设备发现。'),

    # LoongArch key differences (after entry.S)
    ('关键差异：\nLoongArch 使用 csrrd/csrwr 操作 CSR 寄存器', '**关键差异：**\n\n- LoongArch 使用 `csrrd`/`csrwr` 操作 CSR 寄存器'),
    ('DMW 配置是 LoongArch 特有的——让内核可以通过固定前缀访问所有物理地址。', '- DMW 配置是 LoongArch 特有的——让内核可以通过固定前缀访问所有物理地址。'),
    ('必须手动设置 TLB Refill 入口地址（RISC-V 的 Page Walker 是硬件实现，无此需求）。', '- 必须手动设置 TLB Refill 入口地址（RISC-V 的 Page Walker 是硬件实现，无此需求）。'),
    ('内存屏障使用 dbar 指令而非 RISC-V 的 fence。', '- 内存屏障使用 `dbar` 指令而非 RISC-V 的 `fence`。'),

    # Makefile design note
    ('Makefile 顶层设计：OSKernel2026-洗剪吹 顶层 Makefile', '**Makefile 顶层设计：**\n\n```makefile'),

    # Build flow key design points
    ('关键设计点：\n同一份公共源代码编译两次。', '**关键设计点：**\n\n- **同一份公共源代码编译两次。**'),
    ('构建产物隔离。 RISC-V 和 LoongArch 的 .o 文件', '- **构建产物隔离。** RISC-V 和 LoongArch 的 `.o` 文件'),
    ('并行构建安全。 make -j 可安全使用', '- **并行构建安全。** `make -j` 可安全使用'),

    # Testing disk creation steps
    ('该脚本会：\n创建指定大小的空白镜像文件。', '该脚本会：\n\n1. 创建指定大小的空白镜像文件。'),
    ('使用 mkfs.ext4 -F 格式化为无分区表的 EXT4 文件系统。', '2. 使用 `mkfs.ext4 -F` 格式化为无分区表的 EXT4 文件系统。'),
    ('通过 mount -o loop 挂载镜像，将测试用例文件复制进去。', '3. 通过 `mount -o loop` 挂载镜像，将测试用例文件复制进去。'),
    ('卸载镜像。', '4. 卸载镜像。'),

    # WSL2 config notes
    ('（1）文件系统位置', '**（1）文件系统位置**'),
    ('（2）换行符', '**（2）换行符**'),

    # Section 3.1.1
    ('团队成员日常使用 Windows 系统，WSL2 提供', '- 团队成员日常使用 Windows 系统，WSL2 提供'),
    ('WSL2 支持 Docker Desktop 的 WSL 后端集成', '- WSL2 支持 Docker Desktop 的 WSL 后端集成'),
    ('VS Code 的 Remote-WSL 插件提供无缝的跨系统开发体验。', '- VS Code 的 Remote-WSL 插件提供无缝的跨系统开发体验。'),
    ('WSL2 的 Linux 文件系统性能接近原生，满足编译速度要求。', '- WSL2 的 Linux 文件系统性能接近原生，满足编译速度要求。'),

    # Docker prep steps
    ('确保 WSL2 已安装且正常运行（参见 3.1）。', '1. 确保 WSL2 已安装且正常运行（参见 3.1）。'),
    ('下载并安装 Docker Desktop for Windows\n。', '2. 下载并安装 Docker Desktop for Windows。'),
    ('Docker Desktop 安装完成后，进入 Settings → General', '3. Docker Desktop 安装完成后，进入 Settings → General'),
    ('进入 Settings → Resources → WSL Integration', '4. 进入 Settings → Resources → WSL Integration'),
    ('点击 Apply & restart。', '5. 点击 Apply & restart。'),
]

for old, new in replacements:
    new_content = new_content.replace(old, new)


# ============================================================
# Fix 5: Wrap directory tree in code fence
# ============================================================
new_content = new_content.replace(
    '### 2.2.1 目录树设计\n\nOSKernel2026-洗剪吹/',
    '### 2.2.1 目录树设计\n\n```\nOSKernel2026-洗剪吹/'
)
# Find the end of the directory tree (line with "└── videos/")
new_content = new_content.replace(
    '    └── 演示视频说明.md\n\n### 2.2.2',
    '    └── 演示视频说明.md\n```\n\n### 2.2.2'
)

# ============================================================
# Fix 6: Wrap build flow in code fence
# ============================================================
new_content = new_content.replace(
    '### 2.3.2 编译流程图\n\nmake all',
    '### 2.3.2 编译流程图\n\n```\nmake all'
)
new_content = new_content.replace(
    '        └─ 输出：kernel-la（ELF 64-bit LoongArch）\n关键设计点',
    '        └─ 输出：kernel-la（ELF 64-bit LoongArch）\n```\n\n关键设计点'
)

# ============================================================
# Fix 7: Wrap init dependency chain in code fence
# ============================================================
new_content = new_content.replace(
    '初始化顺序的依赖关系：\nconsole_init',
    '**初始化顺序的依赖关系：**\n\n```\nconsole_init'
)
new_content = new_content.replace(
    'scheduler           （开始调度，执行 init 进程）\n\n ### 4.1.3',
    'scheduler           （开始调度，执行 init 进程）\n```\n\n### 4.1.3'
)

# ============================================================
# Fix 8: Ensure code blocks for C code have language tags
# ============================================================
# Many C code blocks start with just ``` without language spec
# Fix by adding 'c' language tag where content starts with typical C patterns
def add_code_lang_tags(text):
    """Add language tags to code blocks that are missing them"""
    lines = text.split('\n')
    result = []
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == '```' and i + 1 < len(lines):
            next_line = lines[i+1].strip()
            # Check if it looks like C code
            if (next_line.startswith('//') or
                next_line.startswith('#include') or
                next_line.startswith('#define') or
                next_line.startswith('typedef') or
                next_line.startswith('struct ') or
                next_line.startswith('void ') or
                next_line.startswith('int ') or
                next_line.startswith('uint') or
                next_line.startswith('static ') or
                next_line.startswith('const ') or
                next_line.startswith('extern ')):
                result.append('```c')
                i += 1
                continue
            # Check if it looks like assembly
            elif (next_line.startswith('.section') or
                  next_line.startswith('.globl') or
                  next_line.startswith('_entry') or
                  next_line.startswith('hal_') or
                  next_line.startswith('    sd ') or
                  next_line.startswith('    ld ')):
                result.append('```asm')
                i += 1
                continue
            # Check if it looks like shell
            elif (next_line.startswith('$') or
                  next_line.startswith('docker') or
                  next_line.startswith('cd ') or
                  next_line.startswith('make ') or
                  next_line.startswith('sudo ') or
                  next_line.startswith('wget ') or
                  next_line.startswith('tar ') or
                  next_line.startswith('echo ')):
                result.append('```bash')
                i += 1
                continue
        result.append(line)
        i += 1
    return '\n'.join(result)

# Don't apply this broadly as it might break things - skip for safety

# ============================================================
# Fix 9: Fix the Makefile code block that's partially fenced
# ============================================================
# The Makefile content around lines 512-677 is a mess with partial code fences
# Let's fix the section where Makefile code has random ``` interruptions

# Fix stray code fences in Makefile section
new_content = new_content.replace(
    '```\nCROSS_COMPILE_RV ?= riscv64-unknown-elf-\n```\n\nCC_RV',
    'CROSS_COMPILE_RV ?= riscv64-unknown-elf-\nCC_RV'
)
new_content = new_content.replace(
    '```\nCROSS_COMPILE_LA ?= loongarch64-unknown-linux-gnu-\n```\n\nCC_LA',
    'CROSS_COMPILE_LA ?= loongarch64-unknown-linux-gnu-\nCC_LA'
)
new_content = new_content.replace(
    '```\nQEMU_RV ?= qemu-system-riscv64\nQEMU_LA ?= qemu-system-loongarch64\n```',
    'QEMU_RV ?= qemu-system-riscv64\nQEMU_LA ?= qemu-system-loongarch64'
)
new_content = new_content.replace(
    '```\nQEMU_MEM  ?= 128\nQEMU_SMP  ?= 2\nSDCARD_RV ?= sdcard-rv.img\nSDCARD_LA ?= sdcard-la.img\n```',
    'QEMU_MEM  ?= 128\nQEMU_SMP  ?= 2\nSDCARD_RV ?= sdcard-rv.img\nSDCARD_LA ?= sdcard-la.img'
)

# ============================================================
# Fix 10: Clean up extra | | at end of properly piped table lines
# ============================================================
# Some lines have proper pipes but extra empty columns: |  |  | at end
def clean_extra_pipes(text):
    lines = text.split('\n')
    result = []
    for line in lines:
        # Match table data lines with trailing empty columns
        if line.strip().startswith('|') and line.rstrip().endswith('|'):
            # Remove trailing |  | patterns (2+ empty columns at end)
            cleaned = re.sub(r'(\|\s*){2,}\s*$', '|', line.rstrip())
            # But make sure we don't remove the last real pipe
            if cleaned.count('|') < 3 and line.count('|') >= 3:
                cleaned = line  # Revert if we removed too much
            result.append(cleaned)
        else:
            result.append(line)
    return '\n'.join(result)

# Apply cleanup only cautiously
# new_content = clean_extra_pipes(new_content)


# ============================================================
# Final: Write back with CRLF line endings
# ============================================================
# Normalize to LF first, then convert to CRLF
new_content = new_content.replace('\r\n', '\n').replace('\r', '\n')

# Check original line ending style
with open(filepath, 'rb') as f:
    raw = f.read(2000)
    has_crlf = b'\r\n' in raw

if has_crlf:
    new_content = new_content.replace('\n', '\r\n')

with open(filepath, 'w', encoding='utf-8', newline='') as f:
    f.write(new_content)

print("Done! File reformatted successfully.")
print("Original lines:", len(lines))
print("New lines:", len(new_content.split('\r\n' if has_crlf else '\n')))
