# StarryOS_xjc 竞赛测试状态记录

> 基于 StarryOS / ArceOS 框架，目标架构 riscv64  
> 测试镜像：`testsuits-for-oskernel` pre-20250615 (`sdcard-rv.img`)  
> 记录日期：2026-05-18

---

## 当前环境

| 项目 | 状态 | 说明 |
|------|------|------|
| Rust 工具链 | ✅ | rustc 1.95.0, nightly |
| RISC-V target | ✅ | riscv64gc-unknown-none-elf |
| musl 交叉编译器 | ✅ | riscv64-linux-musl-cc (GCC 11.2.1) |
| QEMU | ✅ | qemu-system-riscv64 9.2.1 |
| kernel-rv 编译 | ✅ | 生成 kernel-rv (1.4MB) |
| kernel-la 编译 | ✅ | 生成 kernel-la (3.8MB) |
| Docker | ⚠️ | 已安装但镜像拉取超时，改用预编译 sdcard |

---

## 已实现的系统调用

| syscall | 函数 | 状态 |
|---------|------|------|
| reboot | sys_reboot | ✅ 通过 SBI 关机 |
| sync | sys_sync | ✅ dummy 实现 |
| getuid/geteuid/getgid/getegid | sys_getuid 等 | ✅ 返回 0 |
| setuid/setgid | sys_setuid 等 | ✅ 返回 0 |
| getgroups/setgroups | sys_getgroups 等 | ✅ 返回 0 |
| uname | sys_uname | ✅ 返回模拟 uname |
| sysinfo | sys_sysinfo | ✅ 返回模拟 sysinfo |
| syslog | sys_syslog | ✅ 返回 0 |
| getrandom | sys_getrandom | ✅ 通过 /dev/urandom |
| seccomp | sys_seccomp | ✅ dummy 返回 0 |
| riscv_flush_icache | sys_riscv_flush_icache | ✅ fence.i 实现 |
| getpid/getppid/gettid | ... | 待确认 |
| sched_yield | sys_sched_yield | 待确认 |
| nanosleep / clock_nanosleep | sys_nanosleep 等 | 待确认 |
| gettimeofday | sys_gettimeofday | 待确认 |
| times | sys_times | 待确认 |

---

## 已知未实现的系统调用

| syscall | 说明 |
|---------|------|
| mkdir / mkdirat | 返回 Invalid argument |
| link / symlink / ln | 返回错误 |
| mknod | 未实现 |

---

## 测试结果：basic

**测试日期**：2026-05-18（二次测试，run-all.sh 权限+解释器路径修复后）  
**状态**：❌ 全部 Segfault

### 根本问题

**所有 31 个 basic 子测试均报 `Segmentation fault (core dumped)`**。  
测试程序能被扫描并执行，但一启动就段错误。

可能原因：`fork()` 的进程内存复制有缺陷，或 `execve` 加载 ELF 后用户态内存布局有问题。

### 各子测试状态

| 测试 | musl | glibc | 错误 |
|------|------|-------|------|
| brk | ❌ | ❌ | Segfault |
| chdir | ❌ | ❌ | Segfault |
| clone | ❌ | ❌ | Segfault |
| close | ❌ | ❌ | Segfault |
| dup/dup2 | ❌ | ❌ | Segfault |
| execve | ❌ | ❌ | Segfault |
| exit | ❌ | ❌ | Segfault |
| fork | ❌ | ❌ | Segfault |
| fstat | ❌ | ❌ | Segfault |
| getcwd | ❌ | ❌ | Segfault |
| getdents | ❌ | ❌ | Segfault |
| getpid/getppid | ❌ | ❌ | Segfault |
| gettimeofday | ❌ | ❌ | Segfault |
| mkdir_ | ❌ | ❌ | Segfault |
| mmap/munmap | ❌ | ❌ | Segfault |
| mount/umount | ❌ | ❌ | Segfault |
| open/openat | ❌ | ❌ | Segfault |
| pipe | ❌ | ❌ | Segfault |
| read/write | ❌ | ❌ | Segfault |
| sleep | ❌ | ❌ | Segfault |
| times | ❌ | ❌ | Segfault |
| uname | ❌ | ❌ | Segfault |
| unlink | ❌ | ❌ | Segfault |
| wait/waitpid | ❌ | ❌ | Segfault |
| yield | ❌ | ❌ | Segfault |

### 已完成修复

1. ✅ run-all.sh 权限：`chmod +x` 解决"not found"
2. ✅ .sh 解释器查找：load_user_app 中 shell 路径从硬编码 `/bin/sh` 改为查找 `/musl/busybox` 等
3. ⏳ 待修复：fork/clone 进程创建（导致 Segfault 的根因）

---

## 测试结果汇总

| 测试组 | musl | glibc | 备注 |
|--------|------|-------|------|
| os-selftest | ✅ | - | 内嵌测试，内核启动正常 |
| basic | ❌ | ❌ | run-all.sh 不存在 |
| busybox | 待测 | 待测 | |
| libctest | 待测 | 待测 | |
| libcbench | 待测 | 待测 | |
| lmbench | 待测 | 待测 | |
| lua | 待测 | 待测 | |
| iozone | 待测 | 待测 | |
| iperf | 待测 | 待测 | |
| netperf | 待测 | 待测 | |
| cyclictest | 待测 | 待测 | |
| unixbench | 待测 | 待测 | |
| ltp | 待测 | 待测 | |

---

## 下一步

1. 调查 basic 测试组 `run-all.sh` 缺失的原因（需挂载 sdcard-rv.img 查看目录结构）
2. 逐个测试组运行并记录结果
3. 根据失败的测试点补充 syscall 实现
