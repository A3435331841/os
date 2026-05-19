# Stage 07: 网络、IPC、信号、I/O多路复用

## 修改文件

- `Cargo.toml` ← 本目录（v4: 添加 axnet 依赖）
- `kernel/Cargo.toml` ← 本目录（FINAL: 添加 net-ng, net 相关 linux-raw-sys features）
- `kernel/src/syscall/mod.rs` ← 从源项目复制（FINAL 版本，包含所有 193 个 syscall）

## 新增文件（从源项目直接复制）

网络：
- `kernel/src/syscall/net/mod.rs`
- `kernel/src/syscall/net/socket.rs`
- `kernel/src/syscall/net/io.rs`
- `kernel/src/syscall/net/addr.rs`
- `kernel/src/syscall/net/cmsg.rs`
- `kernel/src/syscall/net/name.rs`
- `kernel/src/syscall/net/opt.rs`

IPC：
- `kernel/src/syscall/ipc/mod.rs`
- `kernel/src/syscall/ipc/msg.rs`
- `kernel/src/syscall/ipc/shm.rs`

信号：
- `kernel/src/syscall/signal.rs`

I/O 多路复用：
- `kernel/src/syscall/io_mpx/mod.rs`
- `kernel/src/syscall/io_mpx/poll.rs`
- `kernel/src/syscall/io_mpx/select.rs`
- `kernel/src/syscall/io_mpx/epoll.rs`
