# Stage 03: 宏内核基础框架

## 修改文件（使用本目录中的版本覆盖）

- `Cargo.toml` ← 本目录（v2: 添加 xjc-kernel 依赖）
- `src/main.rs` ← 本目录（v2: 调用 kernel entry）

## 新增文件

使用本目录中的版本：
- `kernel/Cargo.toml` ← 本目录（v1: 最小依赖）
- `kernel/src/lib.rs` ← 本目录（v1: 只有 entry + config）

从源项目直接复制：
- `kernel/src/entry.rs`
- `kernel/src/config/mod.rs`
- `kernel/src/config/riscv64.rs`
- `kernel/src/config/loongarch64.rs`
- `kernel/src/config/aarch64.rs`
- `kernel/src/config/x86_64.rs`

## 仓库新增结构

```
kernel/
├── Cargo.toml
└── src/
    ├── lib.rs
    ├── entry.rs
    └── config/
        ├── mod.rs
        ├── riscv64.rs
        ├── loongarch64.rs
        ├── aarch64.rs
        └── x86_64.rs
```
