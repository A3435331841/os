# Stage 05: 文件系统

## 修改文件（使用本目录中的版本覆盖）

- `Cargo.toml` ← 本目录（v3: 添加 axfs, axdriver 等）
- `kernel/Cargo.toml` ← 本目录（v3: 添加文件系统依赖）
- `kernel/src/lib.rs` ← 本目录（v3: 添加 file, pseudofs 模块）

## 新增文件（从源项目直接复制）

文件描述符管理：
- `kernel/src/file/mod.rs`
- `kernel/src/file/fs.rs`
- `kernel/src/file/pipe.rs`
- `kernel/src/file/epoll.rs`
- `kernel/src/file/event.rs`
- `kernel/src/file/net.rs`
- `kernel/src/file/pidfd.rs`
- `kernel/src/file/signalfd.rs`

伪文件系统：
- `kernel/src/pseudofs/mod.rs`
- `kernel/src/pseudofs/fs.rs`
- `kernel/src/pseudofs/file.rs`
- `kernel/src/pseudofs/dir.rs`
- `kernel/src/pseudofs/device.rs`
- `kernel/src/pseudofs/proc.rs`
- `kernel/src/pseudofs/tmp.rs`
- `kernel/src/pseudofs/dev/mod.rs`
- `kernel/src/pseudofs/dev/event.rs`
- `kernel/src/pseudofs/dev/fb.rs`
- `kernel/src/pseudofs/dev/log.rs`
- `kernel/src/pseudofs/dev/loop.rs`
- `kernel/src/pseudofs/dev/memtrack.rs`
- `kernel/src/pseudofs/dev/rtc.rs`
- `kernel/src/pseudofs/dev/tty/mod.rs`
- `kernel/src/pseudofs/dev/tty/ntty.rs`
- `kernel/src/pseudofs/dev/tty/ptm.rs`
- `kernel/src/pseudofs/dev/tty/pts.rs`
- `kernel/src/pseudofs/dev/tty/pty.rs`
- `kernel/src/pseudofs/dev/tty/terminal/mod.rs`
- `kernel/src/pseudofs/dev/tty/terminal/job.rs`
- `kernel/src/pseudofs/dev/tty/terminal/ldisc.rs`
- `kernel/src/pseudofs/dev/tty/terminal/termios.rs`
