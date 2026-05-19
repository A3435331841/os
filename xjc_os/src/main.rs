#![no_std]
#![no_main]

extern crate alloc;

use alloc::{borrow::ToOwned, vec::Vec};

#[cfg(target_arch = "riscv64")]
pub const CMDLINE: &[&str] = &["/musl/busybox", "sh", "-c", concat!("TEST_GROUP=all\n", include_str!("init.sh"))];

#[cfg(target_arch = "loongarch64")]
pub const CMDLINE: &[&str] = &["/la-init"];

#[unsafe(no_mangle)]
fn main() {
    let args = CMDLINE
        .iter()
        .copied()
        .map(str::to_owned)
        .collect::<Vec<_>>();
    let envs = [];

    xjc_kernel::entry::init(&args, &envs);
}
