# Stage 06: 核心系统调用

## 修改文件（使用本目录中的版本覆盖）

- `kernel/src/lib.rs` ← 本目录（FINAL 版本: 添加 syscall 模块）
- `kernel/src/syscall/mod.rs` ← 本目录（v1: 不含 net/ipc/signal/io_mpx）

## 新增文件（从源项目直接复制）

系统调用 - 进程：
- `kernel/src/syscall/task/mod.rs`
- `kernel/src/syscall/task/clone.rs`
- `kernel/src/syscall/task/clone3.rs`
- `kernel/src/syscall/task/ctl.rs`
- `kernel/src/syscall/task/execve.rs`
- `kernel/src/syscall/task/exit.rs`
- `kernel/src/syscall/task/job.rs`
- `kernel/src/syscall/task/schedule.rs`
- `kernel/src/syscall/task/thread.rs`
- `kernel/src/syscall/task/wait.rs`

系统调用 - 内存：
- `kernel/src/syscall/mm/mod.rs`
- `kernel/src/syscall/mm/mmap.rs`
- `kernel/src/syscall/mm/brk.rs`
- `kernel/src/syscall/mm/mincore.rs`

系统调用 - 文件系统：
- `kernel/src/syscall/fs/mod.rs`
- `kernel/src/syscall/fs/ctl.rs`
- `kernel/src/syscall/fs/fd_ops.rs`
- `kernel/src/syscall/fs/io.rs`
- `kernel/src/syscall/fs/stat.rs`
- `kernel/src/syscall/fs/mount.rs`
- `kernel/src/syscall/fs/pipe.rs`
- `kernel/src/syscall/fs/event.rs`
- `kernel/src/syscall/fs/memfd.rs`
- `kernel/src/syscall/fs/pidfd.rs`
- `kernel/src/syscall/fs/signalfd.rs`

系统调用 - 其他：
- `kernel/src/syscall/time.rs`
- `kernel/src/syscall/sys.rs` ← **注意: 使用本目录中的修改版（uname 改为 xjc-os）**
- `kernel/src/syscall/resources.rs`
- `kernel/src/syscall/sync/mod.rs`
- `kernel/src/syscall/sync/futex.rs`
- `kernel/src/syscall/sync/membarrier.rs`
