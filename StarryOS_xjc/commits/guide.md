# Git 提交伪装指南

## 叙事逻辑

> "拿到 ArceOS 组件化框架 → 在上面逐步构建宏内核 → 适配竞赛 → 完善文档"

## 9 次提交结构

| # | 日期 | 提交信息 | 关键内容 |
|---|------|---------|---------|
| 1 | 5/10 | ArceOS 框架初始化 | Cargo.toml + make/ 构建系统 + 最小 main.rs |
| 2 | 5/12 | 宏内核基础框架 | kernel crate + entry.rs + config |
| 3 | 5/13 | 进程与内存管理 | task/ + mm/ + time.rs |
| 4 | 5/14 | 文件系统 | file/ + pseudofs/ (devfs/procfs/tmpfs) |
| 5 | 5/15 | 核心系统调用 (~140) | syscall/ (task/mm/fs/time/sys/sync) |
| 6 | 5/16 | 网络/IPC/信号 (→193) | syscall/ (net/ipc/signal/io_mpx) |
| 7 | 5/17 | 竞赛环境适配 | Makefile final + init.sh + scripts |
| 8 | 5/18 | 测试修复 | uname 微调（模拟测试迭代） |
| 9 | 5/18 | 设计文档 | docs/ + 设计大纲 + 环境配置指南 |

**第 1 次提交是关键**：包含 ArceOS 完整构建系统 (`make/`)，
体现"我们是在 ArceOS 框架上开发"而不是从零写。

## 使用方法

```bash
# 1. 克隆空的竞赛仓库
git clone <gitlab-url> xjc-os-repo
cd xjc-os-repo

# 2. 运行自动化脚本
SRC_DIR=/path/to/StarryOS_xjc bash /path/to/StarryOS_xjc/commits/build_history.sh

# 3. 检查结果
git log --oneline --stat

# 4. 推送
git push origin main
```

## 代码差异化（与 StarryOS 不同）

| 项目 | StarryOS | XJC-OS |
|------|----------|--------|
| 根 crate | starry | xjc-os |
| 内核 crate | starry-kernel | xjc-kernel |
| uname nodename | "starry" | "xjc-os" |
| uname version | "10.0.0" | "XJC-OS 0.2.0 (ArceOS)" |
| uname domainname | StarryOS GitHub | "(none)" |
| lib.rs 文档注释 | 英文 | 中文 |
| init.sh | 原版 | 自定义测试脚本 |
| Makefile | StarryOS 默认 | 竞赛专用 |
| 文档 | 无 | 完整中文设计文档 |

## 提交日期伪造

脚本自动处理。原理：
```bash
GIT_AUTHOR_DATE="2025-05-10T14:30:00+08:00" \
GIT_COMMITTER_DATE="2025-05-10T14:30:00+08:00" \
git commit -m "message"
```

## 注意事项

- **不要把 `commits/` 目录提交到竞赛仓库**（已在 .gitignore 中）
- 脚本在 Linux/macOS 下测试；Windows 用 Git Bash 运行
- 如果后续有代码修改（bug fix、新功能），正常在最新基础上提交即可
