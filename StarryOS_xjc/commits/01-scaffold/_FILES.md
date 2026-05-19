# Stage 01: ArceOS 框架初始化

## 新增文件

使用本目录中的版本：
- `.gitignore` ← 本目录
- `Cargo.toml` ← 本目录（ArceOS 依赖，无 kernel crate）
- `src/main.rs` ← 本目录（最小 ArceOS 应用）
- `README.md` ← 本目录（简短版）
- `Makefile` ← 本目录（基础版，包含 make/ 的 include）

从源项目直接复制：
- `rust-toolchain.toml`
- `rustfmt.toml`
- `make/Makefile`
- `make/build.mk`
- `make/cargo.mk`
- `make/config.mk`
- `make/defconfig.toml`
- `make/deps.mk`
- `make/dwarf.sh`
- `make/features.mk`
- `make/platform.mk`
- `make/qemu.mk`
- `make/utils.mk`

## 仓库状态

```
.
├── .gitignore
├── Cargo.toml
├── Makefile
├── README.md
├── rust-toolchain.toml
├── rustfmt.toml
├── make/
│   ├── Makefile
│   ├── build.mk
│   ├── cargo.mk
│   ├── config.mk
│   ├── defconfig.toml
│   ├── deps.mk
│   ├── dwarf.sh
│   ├── features.mk
│   ├── platform.mk
│   ├── qemu.mk
│   └── utils.mk
└── src/
    └── main.rs
```

## 叙事说明

这个提交体现"我们从 ArceOS 框架出发"。
包含完整的 ArceOS 构建系统和依赖声明，
验证框架本身能正常编译启动后才开始开发宏内核。
