# Stage 02: 构建系统

## 新增文件

以下文件全部从源项目直接复制（这些是 ArceOS 构建系统，不需要修改）：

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
- `Makefile` ← 本目录（基础版本，还没有竞赛适配）

## 仓库新增结构

```
.
├── Makefile          ← 新增（基础版）
└── make/             ← 新增（整个目录）
    ├── Makefile
    ├── build.mk
    ├── cargo.mk
    ├── config.mk
    ├── defconfig.toml
    ├── deps.mk
    ├── dwarf.sh
    ├── features.mk
    ├── platform.mk
    ├── qemu.mk
    └── utils.mk
```
