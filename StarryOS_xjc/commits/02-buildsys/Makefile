# XJC-OS Makefile
# Based on ArceOS build system

include make/Makefile

# 开发构建目标
.PHONY: rv la rootfs

ARCH ?= riscv64
LOG ?= info

rv: ARCH = riscv64
rv:
	$(MAKE) ARCH=riscv64 BUS=mmio APP_FEATURES=qemu LOG=$(LOG) run

la: ARCH = loongarch64
la:
	$(MAKE) ARCH=loongarch64 APP_FEATURES=qemu LOG=$(LOG) run

rootfs:
	@echo "Downloading rootfs for $(ARCH)..."
	@if [ "$(ARCH)" = "riscv64" ]; then \
		wget -O rootfs.img.xz "https://github.com/oscomp/testsuits-for-oskernel/releases/download/2025-03-05/sdcard-riscv64.img.xz" && xz -dk rootfs.img.xz; \
	fi
