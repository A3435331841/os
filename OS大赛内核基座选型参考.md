# OS 大赛内核基座选型参考

> 基于 2025 年全国大学生操作系统大赛（OSKernel2025）参赛队伍技术选型整理
> 整理时间：2026-05-11

---

## 一、各基座详细介绍

### 1. ArceOS

| 项目 | 内容 |
|------|------|
| **定位** | 实验性组件化 unikernel |
| **架构** | 组件化 unikernel（应用与内核静态链接，各模块松耦合可插拔） |
| **语言** | Rust（51.5%）+ C（43.6%） |
| **架构支持** | ✅ RISC-V 64 ✅ x86_64 ✅ AArch64 ✅ LoongArch64 |
| **核心特点** | 模块可独立复用（axalloc、axhal、axtask 等可作为独立 Cargo 依赖引用）；支持 FIFO/RR/CFS 调度 + SMP 多核；支持 smoltcp 网络栈、VirtIO 驱动；同时支持 Rust 和 C 应用开发 |
| **适合场景** | 想在此基础上扩展功能模块、不想从零开始的队伍 |
| **GitHub** | https://github.com/arceos-org/arceos |

### 2. StarryOS

| 项目 | 内容 |
|------|------|
| **定位** | 基于 ArceOS 的宏内核操作系统 |
| **架构** | 宏内核，构建在 ArceOS 组件之上 |
| **语言** | Rust（94.6%） |
| **架构支持** | ✅ RISC-V 64（默认） ✅ LoongArch64 ✅ AArch64 🔄 x86_64（开发中） |
| **核心特点** | 直接使用 ArceOS 的构建工具链和 Musl 工具链；在 ArceOS 组件层上封装出宏内核接口 |
| **适合场景** | 需要宏内核 API 兼容性，又想要 ArceOS 组件生态 |
| **GitHub** | https://github.com/Starry-OS/StarryOS |

### 3. xv6

| 项目 | 内容 |
|------|------|
| **定位** | MIT 教学操作系统，非工业级 |
| **架构** | 经典宏内核，模仿 Unix V6 设计 |
| **语言** | C（92.4%）+ 少量汇编 |
| **架构支持** | ✅ RISC-V 64 |
| **代码量** | 小（几千行） |
| **核心特点** | 极其简洁，代码量少，容易理解全貌；配套 MIT 6.1810 课程，学习资料丰富；生态成熟，大量参赛队基于 xv6 修改；C 语言，适合熟悉 C 的团队 |
| **适合场景** | 想快速上手、团队熟悉 C 语言 |
| **GitHub** | https://github.com/mit-pdos/xv6-riscv |

### 4. rCore-Tutorial-v3

| 项目 | 内容 |
|------|------|
| **定位** | 教学用类 Unix 操作系统，从零 Rust 编写 |
| **架构** | 宏内核 |
| **语言** | Rust（96.1%） |
| **架构支持** | ✅ RISC-V 64（qemu + K210 开发板） |
| **代码量** | 约 4K+ 行 |
| **核心特点** | 配套中文教程，章节递进（Lib-OS → 完整系统 10 章）；专为无 OS/汇编背景的初学者设计；支持多进程/线程、轮转调度、虚拟内存、简易文件系统、Shell |
| **适合场景** | 想学 Rust 写 OS 的初学者，需要完整中文文档的队伍 |
| **GitHub** | https://github.com/rcore-os/rCore-Tutorial-v3 |

### 5. NPUcore

| 项目 | 内容 |
|------|------|
| **定位** | 西北工业大学历年迭代的竞赛 OS |
| **架构** | 宏内核 |
| **语言** | Rust |
| **架构支持** | ✅ RISC-V 64 ✅ LoongArch64 |
| **核心特点** | 源自 OS 竞赛，多年迭代成熟度高；支持 100+ 系统调用，信号机制、线程等较完整；从 NPUcore → NPUcore-lwext4 → NPUcore-BLOSSOM 持续演进 |
| **适合场景** | 需要功能完整的竞赛基座，西北工大系的传承代码可直接复用 |

### 6. ByteOS

| 项目 | 内容 |
|------|------|
| **定位** | 开源 POSIX 兼容内核 |
| **架构** | 分层模块化（crates → arch → modules → kernel） |
| **语言** | Rust（96.5%） |
| **架构支持** | ✅ RISC-V 64 ✅ AArch64 ✅ x86_64 ✅ LoongArch64 |
| **核心特点** | POSIX 兼容性较好，能跑 busybox、lua、redis-server；支持 VIRTIO 块设备/网络、VFS、SMP、async/await |
| **适合场景** | 追求 POSIX 兼容性、需要跑复杂用户态程序 |

### 7. RT-Thread Smart

| 项目 | 内容 |
|------|------|
| **定位** | RT-Thread 的微内核版本，面向带 MMU 处理器 |
| **架构** | 微内核（用户态/内核态分离） |
| **语言** | C |
| **架构支持** | ARM / RISC-V / x86 等 |
| **核心特点** | 工业级成熟度（RT-Thread 生态）；丰富驱动和组件库；支持进程隔离；实时性较好 |
| **适合场景** | 需要工业级驱动支持、使用 C 语言 |
| **官网** | https://www.rt-thread.io |

### 8. Asterinas

| 项目 | 内容 |
|------|------|
| **定位** | 生产级、内存安全的 Linux 替代品 |
| **架构** | framekernel（框架内核）——宏内核性能 + 微内核安全隔离 |
| **语言** | Rust（88.2%） |
| **架构支持** | ✅ x86-64（Tier 1） 🔄 RISC-V 64（Tier 2） 🔄 LoongArch（Tier 3） |
| **核心特点** | 230+ Linux 系统调用，性能对标 Linux；unsafe Rust 限定在极小框架层，其余全 safe Rust；内存管理方案 CortenMM 获 SOSP 2025 最佳论文奖；配套 OSDK 工具链 |
| **适合场景** | 追求生产级质量、想做 Linux 兼容、不局限于竞赛 |
| **GitHub** | https://github.com/asterinas/asterinas |

---

## 二、2025 年参赛队伍技术选型统计

共统计 33 支参赛队，以下是完整的基座使用分布：

### ArceOS 系（5 队）

| 队伍 | 学校 | 项目名 |
|------|------|--------|
| （未命名） | 清华大学 | undefined-os / starry-next |
| 模仿游戏 | 燕山大学 | - |
| StarryX | 杭州电子科技大学 | ArceOS 宏内核扩展 |
| 狗剩 | 海南大学 | - |
| AstranciA | 哈尔滨工业大学（深圳） | AstrancE |

### xv6 系（6 队）

| 队伍 | 学校 | 项目名 |
|------|------|--------|
| reXvapor | 吉林大学 | - |
| 智核速启队 | 武汉大学 | SC7 (SmartCore7) |
| F7LY | 武汉大学 | - |
| RuOK | 武汉大学 | xv6 RISC-V + 自研龙芯 |
| 啊对的对的,嗷不对不对 | 华中科技大学 | AddddOS |
| 静春山 | 中山大学 | xv6-riscv |

### StarryOS（2 队）

| 队伍 | 学校 | 项目名 |
|------|------|--------|
| Starry Mix | 清华大学 | - |
| 九莲宝灯一向听 | 天津理工大学 | - |

### rCore-Tutorial-v3（2 队）

| 队伍 | 学校 | 项目名 |
|------|------|--------|
| SubsToKernel | 北京科技大学 | - |
| KernalCraft | 中山大学 | - |

### NPUcore 系（4 队）

| 队伍 | 学校 | 项目名 |
|------|------|--------|
| 西北工业大学一二三队 | 西北工业大学 | NPUcore-lwext4 |
| NPUcore-BLOSSOM | 西北工业大学 | - |
| 广告位招租 | 西安电子科技大学 | NPUcore |

### 其他基座（各 1 队）

| 队伍 | 学校 | 基座 |
|------|------|------|
| Moncake | 天津大学 | ByteOS |
| 高清的KernelX | 杭州电子科技大学 | RT-Thread Smart |
| NexusOS | 郑州大学 | Asterinas |
| 如有名字队 | 南开大学 | TrustOS |
| 塔特林设计局 | 华中科技大学 | TrustOS |

### 自研 from-scratch（7 队）

| 队伍 | 学校 | 说明 |
|------|------|------|
| 再来一次 (EchoOS) | 内蒙古大学 | Rust from-scratch |
| 火箭队 (RocketOS) | 哈尔滨工业大学 | Rust from-scratch |
| sudo_pacman_Syu | 同济大学 | 原创宏内核架构 |
| Chronix | 哈尔滨工业大学（深圳） | Rust from-scratch |
| Del0n1x | 哈尔滨工业大学（深圳） | Rust from-scratch |
| rustflyer | 哈尔滨工业大学（深圳） | Rust（参考 Phoenix/ArceOS） |
| NoAxiom | 杭州电子科技大学 | 独立开发（参考 rCore 教程） |

---

## 三、快速选型建议

| 团队情况 | 推荐基座 | 理由 |
|---------|---------|------|
| Rust 新手，想要完整中文教程 | **rCore-Tutorial-v3** | 10 章中文教程，从零讲起 |
| 熟悉 C，想快速出活 | **xv6** | 代码极简，资料丰富，上手最快 |
| 有 Rust 基础，想要模块化灵活扩展 | **ArceOS** | 组件化设计，可按需选模块，5 个队选择 |
| 想要宏内核 + Rust + 多架构 | **StarryOS** | ArceOS 上的宏内核封装 |
| 想要竞赛传承代码、功能较完整 | **NPUcore** | OS 竞赛多年迭代，100+ 系统调用 |
| 追求 Linux 兼容、生产级质量 | **Asterinas** | 230+ 系统调用，SOSP 论文背书 |
| 倾向 C 语言、需要工业级驱动 | **RT-Thread Smart** | 成熟工业级生态 |
| 想挑战自我，完全从零编写 | 自研 | 需要强 Rust/C 功底 |

---

## 四、选型要点总结

1. **语言选择**：C（xv6、RT-Thread Smart）vs Rust（其余大部分）。如果团队 Rust 经验不足且时间紧，C 是务实选择；如果想学 Rust 或看重内存安全，选 Rust 基座。

2. **多架构支持**：如果目标不止 RISC-V 还需要 LoongArch，注意看各基座的架构支持表。

3. **文档与社区**：rCore 中文教程最完善；xv6 资料最丰富（MIT 课程 + 大量博客）；ArceOS/StarryOS 社区活跃度最高。NPUcore 有西北工大历年文档传承。

4. **从零还是改基座**：7 个队选择了 from-scratch，剩下 26 个队选了现有基座。时间充裕且基础好可以考虑自研，否则建议选一个活跃的基座。

5. **成熟度与稳定性**：xv6 < rCore < StarryOS < ArceOS < NPUcore < Asterinas < RT-Thread Smart（大致从左到右越来越成熟/工业级，但教学友好度相反）。
