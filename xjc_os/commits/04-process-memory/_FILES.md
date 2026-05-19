# Stage 04: 进程管理与虚拟内存

## 修改文件（使用本目录中的版本覆盖）

- `kernel/Cargo.toml` ← 本目录（v2: 添加 axtask, axmm, starry-vm 等依赖）
- `kernel/src/lib.rs` ← 本目录（v2: 添加 task, mm, time 模块）

## 新增文件（从源项目直接复制）

进程管理：
- `kernel/src/task/mod.rs`
- `kernel/src/task/ops.rs`
- `kernel/src/task/user.rs`
- `kernel/src/task/signal.rs`
- `kernel/src/task/timer.rs`
- `kernel/src/task/futex.rs`
- `kernel/src/task/stat.rs`
- `kernel/src/task/resources.rs`

内存管理：
- `kernel/src/mm/mod.rs`
- `kernel/src/mm/access.rs`
- `kernel/src/mm/io.rs`
- `kernel/src/mm/loader.rs`
- `kernel/src/mm/aspace/mod.rs`
- `kernel/src/mm/aspace/backend/mod.rs`
- `kernel/src/mm/aspace/backend/cow.rs`
- `kernel/src/mm/aspace/backend/file.rs`
- `kernel/src/mm/aspace/backend/linear.rs`
- `kernel/src/mm/aspace/backend/shared.rs`

时间管理：
- `kernel/src/time.rs`

## 仓库新增结构

```
kernel/src/
├── task/
│   ├── mod.rs
│   ├── ops.rs
│   ├── user.rs
│   ├── signal.rs
│   ├── timer.rs
│   ├── futex.rs
│   ├── stat.rs
│   └── resources.rs
├── mm/
│   ├── mod.rs
│   ├── access.rs
│   ├── io.rs
│   ├── loader.rs
│   └── aspace/
│       ├── mod.rs
│       └── backend/
│           ├── mod.rs
│           ├── cow.rs
│           ├── file.rs
│           ├── linear.rs
│           └── shared.rs
└── time.rs
```
