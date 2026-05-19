#![no_std]
#![no_main]

extern crate alloc;
extern crate axruntime;

#[macro_use]
extern crate axlog;

#[unsafe(no_mangle)]
fn main() {
    info!("XJC-OS starting...");
    info!("Based on ArceOS component framework");
    info!("Kernel initialized successfully.");
}
