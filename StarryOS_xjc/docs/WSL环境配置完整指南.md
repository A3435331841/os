# XJC-OS WSL 开发环境配置完整指南

> 2026 OS内核实现赛 - 队伍：洗剪吹
> 适用：Ubuntu 22.04 / 24.04 on WSL2

---

## 0. 前置条件

- Windows 10 2004+ 或 Windows 11
- 开启虚拟化（BIOS: VT-x/AMD-V）
- 至少 20GB 空闲磁盘空间（建议 40GB+）
- 建议 16GB+ 主机内存（分 8GB 给 WSL）

---

## 1. WSL2 安装

### 1.1 安装 WSL

以管理员身份打开 PowerShell 或 Windows Terminal，执行：

```powershell
wsl --install -d Ubuntu-22.04
```

如需 Ubuntu 24.04：
```powershell
wsl --install -d Ubuntu-24.04
```

首次启动会提示创建 Linux 用户名和密码（记住此密码，后续 sudo 需要）。

### 1.2 更新系统

```bash
sudo apt update && sudo apt upgrade -y
```

### 1.3 配置 WSL 内存（重要）

在 Windows 用户目录（`C:\Users\<你的用户名>\`）创建 `.wslconfig`：

```ini
[wsl2]
memory=8GB
swap=4GB
processors=4
```

PowerShell 中重启 WSL 使配置生效：
```powershell
wsl --shutdown
```

然后重新打开 WSL 终端。

---

## 2. 基础依赖安装

### Ubuntu 22.04

```bash
sudo apt install -y \
    build-essential git curl wget \
    pkg-config libssl-dev \
    python3 cmake ninja-build \
    flex bison bc cpio \
    unzip xz-utils e2fsprogs \
    libglib2.0-dev libpixman-1-dev \
    libfdt-dev device-tree-compiler \
    libslirp-dev zlib1g-dev \
    libaio-dev libcap-ng-dev libattr1-dev \
    autoconf automake libtool
```

### Ubuntu 24.04

> 24.04 主要差异：`libslirp-dev` → `libslirp0.8-dev`（或 `libslirp0-dev`），其他包名一致。

```bash
sudo apt install -y \
    build-essential git curl wget \
    pkg-config libssl-dev \
    python3 cmake ninja-build \
    flex bison bc cpio \
    unzip xz-utils e2fsprogs \
    libglib2.0-dev libpixman-1-dev \
    libfdt-dev device-tree-compiler \
    libslirp0.8-dev zlib1g-dev \
    libaio-dev libcap-ng-dev libattr1-dev \
    autoconf automake libtool
```

> 如果 `libslirp0.8-dev` 找不到，尝试 `apt search libslirp` 查看可用版本。

---

## 3. Rust 工具链

### 3.1 安装 rustup

```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh -s -- -y
source "$HOME/.cargo/env"
```

### 3.2 验证

```bash
rustc --version
# 应输出 rustc 版本号
```

### 3.3 进入项目目录后自动安装所需工具链

项目根目录的 `rust-toolchain.toml` 已指定 `nightly-2026-02-25`：

```bash
cd ~/StarryOS_xjc    # 或你的项目路径
rustup show
# 应显示: active toolchain: nightly-2026-02-25-x86_64-unknown-linux-gnu
```

首次执行 `cargo` 命令时，rustup 会自动下载对应 toolchain 和 targets。

### 3.4 安装构建工具

```bash
cargo install cargo-binutils
cargo install cargo-axplat
cargo install axconfig-gen
```

验证：
```bash
cargo axplat --version
axconfig-gen --version
```

---

## 4. QEMU 9.2.1（源码编译）

> 评测机使用 QEMU 9.2.1，必须版本对齐。

### 4.1 下载源码

```bash
cd ~
wget https://download.qemu.org/qemu-9.2.1.tar.xz
tar xf qemu-9.2.1.tar.xz
cd qemu-9.2.1
```

### 4.2 配置编译（RISC-V + LoongArch 双架构）

```bash
./configure \
    --target-list=riscv64-softmmu,loongarch64-softmmu \
    --prefix=/usr/local/qemu-9.2.1 \
    --enable-slirp
```

> 如果 configure 报错缺少依赖，根据提示用 `apt install` 补充。
> 
> **Ubuntu 24.04 注意**：如果 `--enable-slirp` 报错，尝试 `--enable-slirp=system`

### 4.3 编译安装

```bash
make -j$(nproc)
sudo make install
```

### 4.4 配置 PATH

```bash
echo 'export PATH="/usr/local/qemu-9.2.1/bin:$PATH"' >> ~/.bashrc
source ~/.bashrc
```

### 4.5 验证

```bash
qemu-system-riscv64 --version    # QEMU emulator version 9.2.1
qemu-system-loongarch64 --version
```

---

## 5. 交叉编译工具链（musl）

内核本身用 Rust 编译，但构建系统需要 musl 交叉编译器用于链接和一些辅助编译。

### 5.1 下载预编译工具链

从 [ArceOS setup-musl releases](https://github.com/arceos-org/setup-musl/releases/tag/prebuilt) 下载：

```bash
cd ~

# RISC-V musl
wget https://github.com/arceos-org/setup-musl/releases/download/prebuilt/riscv64-linux-musl-cross.tgz
sudo tar xf riscv64-linux-musl-cross.tgz -C /opt/

# LoongArch musl
wget https://github.com/arceos-org/setup-musl/releases/download/prebuilt/loongarch64-linux-musl-cross.tgz
sudo tar xf loongarch64-linux-musl-cross.tgz -C /opt/
```

### 5.2 配置 PATH

```bash
cat >> ~/.bashrc << 'EOF'
export PATH="/opt/riscv64-linux-musl-cross/bin:$PATH"
export PATH="/opt/loongarch64-linux-musl-cross/bin:$PATH"
EOF
source ~/.bashrc
```

### 5.3 验证

```bash
riscv64-linux-musl-gcc --version
loongarch64-linux-musl-gcc --version
```

---

## 6. 获取项目

### 6.1 克隆

```bash
cd ~
git clone <你的 GitLab 仓库地址> StarryOS_xjc
cd StarryOS_xjc
```

> 注意：竞赛 GitLab 使用 HTTPS 协议，不支持 SSH。

### 6.2 首次编译验证

```bash
# 完整竞赛构建（生成 kernel-rv + kernel-la）
make all
```

首次编译会自动从 crates.io 下载 Rust 依赖，需要数分钟。编译成功后：
- `kernel-rv`: RISC-V 64 内核（~1.5MB）
- `kernel-la`: LoongArch 64 内核（~3.9MB）

### 6.3 分别编译

```bash
make kernel-rv    # 仅 RISC-V
make kernel-la    # 仅 LoongArch
```

---

## 7. 测试磁盘镜像

### 7.1 获取预构建镜像

测试磁盘镜像 `sdcard-rv.img` 可以从以下途径获取：

**方式 A**：从已有项目复制（如果团队有人已构建）
```bash
cp /path/to/sdcard-rv.img ~/testsuits-for-oskernel/
```

**方式 B**：用 Docker 构建（需要 Docker 和 sudo）
```bash
cd ~/testsuits-for-oskernel
sudo service docker start
make docker    # 进入 Docker 环境
make sdcard    # 构建 sdcard-rv.img 和 sdcard-la.img
```

**方式 C**：从评测 Docker 镜像中提取
```bash
docker pull zhouzhouyi/os-contest:20260510
# 运行容器挂载构建
```

### 7.2 运行竞赛测试（RISC-V）

```bash
cd ~/StarryOS_xjc

qemu-system-riscv64 \
    -machine virt \
    -kernel kernel-rv \
    -m 1G \
    -nographic \
    -smp 1 \
    -bios default \
    -drive file=$HOME/testsuits-for-oskernel/sdcard-rv.img,if=none,format=raw,id=x0 \
    -device virtio-blk-device,drive=x0,bus=virtio-mmio-bus.0 \
    -no-reboot \
    -device virtio-net-device,netdev=net \
    -netdev user,id=net \
    -rtc base=utc
```

### 7.3 切换测试组

修改 `src/main.rs` 第 9 行的 `TEST_GROUP=` 值：

```rust
pub const CMDLINE: &[&str] = &["/musl/busybox", "sh", "-c", concat!("TEST_GROUP=basic\n", include_str!("init.sh"))];
```

可选值：`basic`, `busybox`, `lua`, `libctest`, `iozone`, `iperf`, `libcbench`, `lmbench`, `netperf`, `cyclictest`, `unixbench`, `ltp`, `all`

修改后执行 `make kernel-rv` 重新编译。

---

## 8. 离线构建（竞赛提交必须）

评测机不允许在线下载依赖，必须将依赖打包到仓库中。

```bash
cd ~/StarryOS_xjc

# 1. 下载并打包所有 Rust 依赖
make vendor

# 2. 验证离线构建
rm -rf .cargo target kernel-rv kernel-la
mkdir -p .cargo && cp -r _cargo/* .cargo/
make kernel-rv    # 应能成功编译，不访问网络

# 3. 提交到 GitLab
git add vendor _cargo
git commit -m "vendor: offline dependencies for evaluation"
```

**注意**：竞赛评测系统会过滤隐藏目录（如 `.cargo`）。项目使用 `_cargo/`（非隐藏）作为备份，Makefile 中的 `_restore_cargo` 目标会自动恢复。

---

## 9. VSCode + WSL 开发环境

### 9.1 安装扩展

1. 在 Windows 端安装 VSCode
2. 安装扩展 "WSL"（ms-vscode-remote.remote-wsl）
3. 在 WSL 终端中：
```bash
cd ~/StarryOS_xjc
code .
```

### 9.2 安装 Rust 扩展（WSL 端）

首次打开后，VSCode 会提示安装 WSL 端的扩展。安装：
- rust-analyzer
- Even Better TOML

### 9.3 编译-测试快捷键

在 VSCode 终端中：
```bash
make kernel-rv    # Ctrl+Shift+B 可绑定为默认构建任务
```

---

## 10. GDB 调试

### 10.1 终端 1：启动 QEMU 调试模式

```bash
cd ~/StarryOS_xjc
make ARCH=riscv64 BUS=mmio APP_FEATURES=qemu debug
```

### 10.2 终端 2：连接 GDB

```bash
riscv64-linux-musl-gdb \
    target/riscv64gc-unknown-none-elf/release/starryos

(gdb) target remote :1234
(gdb) break rust_main
(gdb) continue
```

---

## 11. 常用命令速查

| 操作 | 命令 |
|------|------|
| 完整竞赛构建 | `make all` |
| 仅编译 RISC-V | `make kernel-rv` |
| 仅编译 LoongArch | `make kernel-la` |
| 运行 RISC-V 测试 | 参见第 7.2 节 |
| 离线依赖打包 | `make vendor` |
| 清理构建 | `make fullclean` |
| 切换 Rust 版本 | `rustup override set nightly-2026-02-25` |
| 添加 target | `rustup target add loongarch64-unknown-none-softfloat` |

---

## 12. 环境验证清单

队友搭建完环境后，逐一检查：

| # | 检查项 | 命令 | 预期 |
|---|--------|------|------|
| 1 | Rust nightly | `cd ~/StarryOS_xjc && rustc --version` | nightly-2026-02-25 |
| 2 | RISC-V target | `rustup target list --installed \| grep riscv64` | riscv64gc-unknown-none-elf |
| 3 | LoongArch target | `rustup target list --installed \| grep loongarch` | loongarch64-unknown-none-softfloat |
| 4 | QEMU RV | `qemu-system-riscv64 --version` | 9.2.1 |
| 5 | QEMU LA | `qemu-system-loongarch64 --version` | 9.2.1 |
| 6 | cargo-axplat | `cargo axplat --version` | 有输出 |
| 7 | axconfig-gen | `axconfig-gen --version` | 有输出 |
| 8 | RV musl-gcc | `riscv64-linux-musl-gcc --version` | 有输出 |
| 9 | LA musl-gcc | `loongarch64-linux-musl-gcc --version` | 有输出 |
| 10 | 编译 RV | `make kernel-rv` | 生成 kernel-rv |
| 11 | 编译 LA | `make kernel-la` | 生成 kernel-la |
| 12 | 运行测试 | QEMU 命令 | 看到 `#### OS COMP TEST GROUP` |

---

## 13. 常见问题

### Q: `cargo` 下载依赖很慢？
A: 配置 crates.io 镜像：
```bash
mkdir -p ~/.cargo
cat > ~/.cargo/config.toml << 'EOF'
[source.crates-io]
replace-with = 'ustc'

[source.ustc]
registry = "sparse+https://mirrors.ustc.edu.cn/crates.io-index/"
EOF
```

### Q: `make kernel-la` 报错找不到 loongarch target？
A:
```bash
rustup target add loongarch64-unknown-none-softfloat
```

### Q: QEMU 报 "Could not find ROM image"？
A: LoongArch 需要 `-machine virt` 参数且只能用 `-kernel *.elf`（不能用 `.bin`）。

### Q: 内核启动后停在 OpenSBI 不动？
A: 检查用 `-smp 1`（当前 SMP 多核需要额外配置）。

### Q: 测试全部 Segfault？
A: 检查 `init.sh` 是否正确设置了动态链接器 symlink（`/lib/ld-linux-riscv64-lp64d.so.1`）。

### Q: WSL 内存不足？
A: 调整 `.wslconfig` 中的 `memory=8GB`，然后 `wsl --shutdown` 重启。

---

> 最后更新：2026-05-19
> 维护者：洗剪吹 队伍
