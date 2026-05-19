# Stage 08: 竞赛环境适配

## 修改文件（使用 FINAL 版本覆盖）

- `Cargo.toml` ← 项目源文件的最终版（添加 qemu feature, vendor-filter, 版本改为 0.2.0-preview.2）
- `Makefile` ← 项目源文件的最终版（竞赛适配: make all, kernel-rv, kernel-la）
- `src/main.rs` ← 项目源文件的最终版（CMDLINE 改为 /busybox）
- `kernel/Cargo.toml` ← 项目源文件的最终版（版本与 workspace 一致）

## 新增文件（从源项目直接复制）

- `src/init.sh` ← 项目源文件
- `scripts/flash.sh`
- `scripts/test.sh`
- `Cargo.lock` ← 从源项目复制
- `LICENSE`
- `NOTICE`

## 注意

这一步需要把 workspace 版本从 "0.1.0" 改为 "0.2.0-preview.2"，
同时 xjc-kernel 的 path 依赖版本也要一起改。
直接用项目源文件的 Cargo.toml 和 kernel/Cargo.toml 覆盖即可。

但是！最终版的 Cargo.toml 里 kernel 叫 starry-kernel。
你需要用 commits/08-competition/ 目录下的版本，里面已经改成了 xjc-kernel。
