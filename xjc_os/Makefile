# OS Kernel Competition 2026 - Team 洗剪吹
# Based on ArceOS framework with Linux-compatible kernel implementation

# Build Options
export LOG := warn
export DWARF := n

# QEMU Options
export BLK := y
export NET := y
export VSOCK := n
export MEM := 1G
export ICOUNT := n

# Generated Options
export A := $(PWD)
export NO_AXSTD := y
export AX_LIB := axfeat

DIR_NAME := $(shell basename $(PWD))

# --- Competition Targets ---

all: kernel-rv kernel-la
	@echo "============================================="
	@echo "  kernel-rv  (RISC-V 64)    OK"
	@echo "  kernel-la  (LoongArch 64) OK"
	@echo "============================================="

kernel-rv: _restore_cargo
	$(MAKE) ARCH=riscv64 BUS=mmio APP_FEATURES=qemu SMP=2 build
	cp $(DIR_NAME)_riscv64-qemu-virt.bin kernel-rv

kernel-la: _restore_cargo
	$(MAKE) ARCH=loongarch64 APP_FEATURES=qemu build
	cp $(DIR_NAME)_loongarch64-qemu-virt.elf kernel-la
	@# Fix ELF for QEMU 9.2.1: set PhysAddr in PT_LOAD to physical addresses,
	@# and set ELF entry point to physical 0x200040
	@python3 scripts/fix-loongarch-elf.py kernel-la auto

# Restore .cargo from _cargo (evaluation system strips hidden dirs)
_restore_cargo:
	@if [ -d _cargo ] && [ ! -d .cargo ]; then \
		mkdir -p .cargo; \
		cp -r _cargo/* .cargo/; \
	fi
	@if [ -d bin ] && [ -d $(HOME)/.cargo/bin ]; then \
		cp -r bin/* $(HOME)/.cargo/bin/ 2>/dev/null || true; \
	fi

# --- Standard Development Targets ---

rootfs:
	@ARCH=$(or $(ARCH),riscv64); \
	IMG=rootfs-$$ARCH.img; \
	if [ ! -f $$IMG ]; then \
		echo "Downloading $$IMG..."; \
		curl -f -L https://github.com/Starry-OS/rootfs/releases/download/20260214/$$IMG.xz -O; \
		xz -d $$IMG.xz; \
	fi; \
	cp $$IMG make/disk.img

build run debug disasm: defconfig
	@$(MAKE) -C make $@

defconfig justrun clean:
	@$(MAKE) -C make $@

# Development run shortcuts
rv: rootfs
	$(MAKE) ARCH=riscv64 BUS=mmio APP_FEATURES=qemu run

la: rootfs
	$(MAKE) ARCH=loongarch64 APP_FEATURES=qemu run

# Vendor dependencies for offline builds
vendor:
	cargo vendor --manifest-path Cargo.toml
	@mkdir -p _cargo
	@echo '[source.crates-io]' > _cargo/config.toml
	@echo 'replace-with = "vendored-sources"' >> _cargo/config.toml
	@echo '' >> _cargo/config.toml
	@echo '[source.vendored-sources]' >> _cargo/config.toml
	@echo 'directory = "vendor"' >> _cargo/config.toml
	@echo "Vendor complete. Run 'git add vendor _cargo' to include in repo."

fullclean: clean
	rm -rf kernel-rv kernel-la vendor .cargo target

.PHONY: all kernel-rv kernel-la _restore_cargo build run justrun debug disasm defconfig clean rootfs rv la vendor fullclean
