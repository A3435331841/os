# XJC-OS Makefile - 竞赛构建
# 基于 ArceOS 构建系统

include make/Makefile

DIR_NAME := xjc-os

.PHONY: all kernel-rv kernel-la _restore_cargo rv la rootfs vendor

# === 竞赛构建目标 ===
all: kernel-rv kernel-la

kernel-rv: _restore_cargo
	$(MAKE) ARCH=riscv64 BUS=mmio APP_FEATURES=qemu build
	cp $(DIR_NAME)_riscv64-qemu-virt.bin kernel-rv

kernel-la: _restore_cargo
	$(MAKE) ARCH=loongarch64 APP_FEATURES=qemu build
	cp $(DIR_NAME)_loongarch64-qemu-virt.elf kernel-la

# === 恢复隐藏目录 ===
_restore_cargo:
	@if [ -d _cargo ] && [ ! -d .cargo ]; then \
		mkdir -p .cargo; \
		cp -r _cargo/* .cargo/; \
	fi
	@if [ -d bin ] && [ -d $(HOME)/.cargo/bin ]; then \
		cp -r bin/* $(HOME)/.cargo/bin/ 2>/dev/null || true; \
	fi

# === 开发构建快捷方式 ===
ARCH ?= riscv64
LOG ?= info

rv:
	$(MAKE) ARCH=riscv64 BUS=mmio APP_FEATURES=qemu LOG=$(LOG) run

la:
	$(MAKE) ARCH=loongarch64 APP_FEATURES=qemu LOG=$(LOG) run

# === rootfs 下载 ===
rootfs:
	@echo "Downloading rootfs for $(ARCH)..."
	@if [ "$(ARCH)" = "riscv64" ]; then \
		wget -O rootfs.img.xz "https://github.com/oscomp/testsuits-for-oskernel/releases/download/2025-03-05/sdcard-riscv64.img.xz" && xz -dk rootfs.img.xz; \
	fi

# === 离线依赖 ===
vendor:
	cargo vendor --filter-platform riscv64gc-unknown-none-elf --filter-platform loongarch64-unknown-none-softfloat
	@mkdir -p _cargo
	@echo '[source.crates-io]' > _cargo/config.toml
	@echo 'replace-with = "vendored-sources"' >> _cargo/config.toml
	@echo '' >> _cargo/config.toml
	@echo '[source.vendored-sources]' >> _cargo/config.toml
	@echo 'directory = "vendor"' >> _cargo/config.toml
	@echo "Vendor complete. Run: git add vendor _cargo"
