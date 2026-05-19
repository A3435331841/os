# OS 竞赛资料库

> 2026年全国大学生OS内核实现赛（初赛）备战资料汇总
>
> 队伍：洗剪叉 | 基座：StarryOS (ArceOS) | 语言：Rust

---

## 目录结构

```
os/
├── 题目.txt                              # 大赛赛题说明（初赛提交/评测/QEMU命令）
├── 初赛页面详细汇总.md                     # 比赛平台页面提取的完整规则（评分/时间/材料要求）
├── 初赛页面详细汇总.html                   # 同上，HTML格式
├── OS大赛内核基座选型参考.md               # 2025年参赛队伍技术选型统计 + 基座对比
│
├── StarryOS/                             # ⭐ StarryOS 上游源代码（GitHub: Starry-OS/StarryOS）
│                                         #    v0.2.0-preview.2，我们的基座
│
├── StarryOS_xjc/                         # ⭐ 我们的竞赛项目（原始C盘备份版）
│   ├── docs/                             #    开发计划、设计大纲、多架构对比、环境指南
│   ├── kernel/src/syscall/               #    207个Linux系统调用实现
│   └── ...
│
├── xjc_os/                               # ⭐ 我们的竞赛项目（WSL修复版同步副本）
│   ├── docs/                             #    同上 + WSL环境配置指南
│   ├── scripts/fix-loongarch-elf.py      #    LoongArch ELF PhysAddr修复脚本
│   └── vendor/                           #    离线依赖打包
│
├── starry-next/                          # 参考项目: 2025年OS大赛清华队伍作品
│                                         #   GitHub: oscomp/starry-next
│                                         #   多架构支持典范（含Mivik page_table fork）
│
├── T202510336995486-3037/                # 参考项目: StarryX（杭州电子科技大学）
│   │                                     #   ArceOS宏内核扩展路线
│   └── README.md
│
├── T202510060995409-3585/                # 参考项目: WenyiOS
│   └── README.md
│
├── T2026103369910203DDUHDU/              # 参考项目: StarryOS（另一支队伍）
│   └── README.md
│
├── arceos/                               # ArceOS 上游框架源码
│   └── README.md                         #    组件化unikernel框架（StarryOS的底层）
│
├── xv6/                                  # xv6-riscv 教学操作系统
│   ├── 设计大纲.md                        #    xv6路线设计大纲
│   ├── 设计文档.md                        #    xv6路线设计文档
│   └── 诊断脚本 (diagnose.py等)
│
├── testsuits-for-oskernel/               # 竞赛测试套件（2025版）
│   ├── basic/                            #    31个基础syscall测试
│   ├── busybox/                          #    busybox命令行工具
│   ├── lua/                              #    Lua脚本测试
│   ├── libc-test/                        #    musl libc功能/回归测试
│   ├── iozone/                           #    文件系统IO性能
│   ├── UnixBench/                        #    系统综合性能基准
│   ├── iperf/                            #    网络性能测试
│   ├── netperf/                          #    网络性能测试
│   ├── lmbench_src/                      #    系统调用/内存延迟微基准
│   ├── libc-bench/                       #    libc性能基准
│   ├── rt-tests-2.7/                     #    实时性测试（cyclictest）
│   ├── ltp-full-20240524/                #    Linux Test Project 子集
│   ├── scripts/                          #    测试运行脚本（*_testcode.sh）
│   ├── Makefile / Makefile.sub           #    测试磁盘镜像构建
│   └── README.md                         #    赛题评测指南
│
└── .vscode/                              # VSCode 工作区配置
```

---

## 快速导航

| 想看什么 | 去哪里 |
|----------|--------|
| 比赛规则要求 | `题目.txt` / `初赛页面详细汇总.md` |
| 怎么选基座 | `OS大赛内核基座选型参考.md` |
| 我们写的代码（原始） | `StarryOS_xjc/` |
| 我们写的代码（WSL修复版） | `xjc_os/` |
| 上游 StarryOS 原版 | `StarryOS/` |
| starry-next 怎么处理多架构 | `starry-next/` |
| 其他队伍怎么做的 | `T2025*/` `T2026*/` |
| 竞赛测试怎么跑 | `testsuits-for-oskernel/` |
| 环境怎么配 | `xjc_os/docs/WSL环境配置完整指南.md` |
| 开发计划 | `xjc_os/docs/开发计划.md` / `StarryOS_xjc/docs/开发计划.md` |
| 多架构对比分析 | `StarryOS_xjc/docs/多架构对比分析.md` |

---

## 主要基座说明

| 基座 | 目录 | 定位 |
|------|------|------|
| **StarryOS** | `StarryOS/` | 上游实验性宏内核（2026-02-25 nightly） |
| **XJC-OS** | `StarryOS_xjc/` `xjc_os/` | 我们基于 StarryOS 的竞赛适配版本 |
| **starry-next** | `starry-next/` | 2025大赛清华队伍版本（多架构参考） |
| **ArceOS** | `arceos/` | 底层组件化 unikernel 框架 |
| **xv6** | `xv6/` | MIT 教学操作系统（备选参考） |

---

## 许可证

各子项目遵循其原始许可证。XJC-OS 基于 Apache License 2.0 发布。
