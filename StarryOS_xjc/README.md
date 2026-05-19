# XJC-OS

**2026年全国大学生操作系统内核实现赛 - 队伍：洗剪吹**

基于 [ArceOS](https://github.com/arceos-org/arceos) 组件化框架构建的 Linux 兼容宏内核操作系统。

## 架构概述

XJC-OS 以 ArceOS 提供的模块化内核基础设施为底座，在其上构建了完整的宏内核功能：

- **ArceOS 基础层**：硬件抽象 (axhal)、内存管理 (axmm)、任务调度 (axtask)、文件系统 (axfs)、网络栈 (axnet)、设备驱动 (axdriver) 等核心组件
- **宏内核层**：Linux 系统调用兼容、进程管理、信号处理、虚拟内存、伪文件系统 (/proc, /dev, /sys)
- **竞赛适配层**：自动测试执行、双架构构建支持、评测机适配

## 支持架构

- RISC-V 64 (riscv64)
- LoongArch 64 (loongarch64)

## 快速开始

### 环境要求

- Rust nightly (通过 rust-toolchain.toml 自动安装)
- QEMU 9.2.1+
- RISC-V / LoongArch 交叉编译工具链 (musl)

### 构建

```bash
# 构建双架构内核（竞赛提交用）
make all

# 单独构建
make kernel-rv    # RISC-V 64
make kernel-la    # LoongArch 64
```

### 本地运行

```bash
# 先下载 rootfs
make ARCH=riscv64 rootfs

# 运行
make rv    # RISC-V 64
make la    # LoongArch 64
```

### 离线构建（评测机）

```bash
# 提交前执行，将依赖打包到项目中
make vendor
git add vendor _cargo
```

## 项目结构

```
.
├── Makefile          # 竞赛构建入口 (make all → kernel-rv + kernel-la)
├── Cargo.toml        # Workspace 配置，ArceOS 依赖声明
├── kernel/           # 宏内核实现
│   └── src/
│       ├── syscall/  # Linux 系统调用实现 (207 个)
│       ├── mm/       # 用户态内存管理
│       ├── task/     # 进程/线程管理
│       ├── file/     # 文件描述符管理
│       └── pseudofs/ # 伪文件系统 (/proc, /dev, /sys)
├── src/
│   ├── main.rs       # 内核入口
│   └── init.sh       # 初始化脚本（自动运行测试）
├── make/             # ArceOS 构建系统
└── docs/             # 文档
```

## 技术特点

1. **组件化架构**：基于 ArceOS 的 crates.io 生态，各模块独立可复用
2. **完整 Linux 兼容**：207 个系统调用支持，覆盖进程、文件、网络、信号等子系统
3. **双架构支持**：同一代码库编译为 RISC-V 64 和 LoongArch 64 内核
4. **EXT4 文件系统**：原生支持 EXT4 文件系统读写
5. **Round-Robin 调度**：支持多任务并发执行

## 许可证

本项目基于 Apache License 2.0 发布。ArceOS 相关组件遵循其原始许可证。
