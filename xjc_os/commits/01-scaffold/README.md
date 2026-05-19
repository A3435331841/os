# XJC-OS

基于 ArceOS 组件化框架的宏内核操作系统。

## 项目说明

XJC-OS 是"洗剪吹"团队参加 2026 全国大学生操作系统内核赛的参赛作品。
采用 ArceOS 提供的硬件抽象层和基础组件，在其上构建支持 Linux 系统调用的宏内核。

## 构建

```bash
# 需要 Rust nightly 工具链（由 rust-toolchain.toml 自动管理）
cargo build --release
```

## 架构

- 目标平台：RISC-V 64 / LoongArch 64
- 基础框架：ArceOS v0.3.0-preview.2
