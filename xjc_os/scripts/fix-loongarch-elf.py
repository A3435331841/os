#!/usr/bin/env python3
"""Fix LoongArch ELF for QEMU 9.2.1 booting.

QEMU 9.2.1 for LoongArch loads kernel segments at their PhysAddr (p_paddr)
and jumps to the ELF entry point. ArceOS sets both to virtual addresses,
but QEMU needs physical addresses for loading and the initial PC.

This script:
1. Subtracts the virtual-physical offset from each PT_LOAD p_paddr
2. Sets the ELF entry point to the physical entry (0x200040 from MZ header)

Usage:
    python3 fix-loongarch-elf.py <elf_file> auto
    python3 fix-loongarch-elf.py <elf_file> <vp_offset_hex>
"""

import os
import re
import struct
import sys


ELF_MAGIC = b'\x7fELF'
PT_LOAD = 1
PHYS_ENTRY = 0x200040  # From MZ/Linux boot header


def read_vp_offset_from_config(elf_path: str) -> int:
    """Read kernel-base-paddr and kernel-base-vaddr from .axconfig.toml."""
    # The config file is in the same directory as the ELF (project root)
    config_path = os.path.join(os.path.dirname(elf_path) or '.', '.axconfig.toml')
    if not os.path.exists(config_path):
        # Try parent dir
        config_path = os.path.join(
            os.path.dirname(os.path.abspath(elf_path)), '.axconfig.toml'
        )
    with open(config_path) as f:
        content = f.read()

    paddr_match = re.search(
        r'kernel-base-paddr\s*=\s*"?([\dxabcdef_]+)"?', content, re.IGNORECASE
    )
    vaddr_match = re.search(
        r'kernel-base-vaddr\s*=\s*"?([\dxabcdef_]+)"?', content, re.IGNORECASE
    )
    if not paddr_match or not vaddr_match:
        print("ERROR: Could not find kernel-base-paddr or kernel-base-vaddr in config")
        sys.exit(1)

    paddr = int(paddr_match.group(1).replace('_', ''), 16)
    vaddr = int(vaddr_match.group(1).replace('_', ''), 16)
    return vaddr - paddr


def fix_elf(path: str, vp_offset: int, fix_entry: bool = True) -> None:
    with open(path, 'r+b') as f:
        header = f.read(64)
        if header[:4] != ELF_MAGIC:
            print(f"ERROR: {path} is not an ELF file")
            sys.exit(1)
        if header[4] != 2:
            print(f"ERROR: {path} is not a 64-bit ELF")
            sys.exit(1)

        e_phoff = struct.unpack_from('<Q', header, 32)[0]
        e_phentsize = struct.unpack_from('<H', header, 54)[0]
        e_phnum = struct.unpack_from('<H', header, 56)[0]

        fixed = 0
        for i in range(e_phnum):
            offset = e_phoff + i * e_phentsize
            f.seek(offset)
            ph = f.read(e_phentsize)
            p_type = struct.unpack_from('<I', ph, 0)[0]

            if p_type == PT_LOAD:
                p_vaddr = struct.unpack_from('<Q', ph, 16)[0]
                old_paddr = struct.unpack_from('<Q', ph, 24)[0]

                if old_paddr >= vp_offset:
                    new_paddr = old_paddr - vp_offset
                    f.seek(offset + 24)
                    f.write(struct.pack('<Q', new_paddr))
                    fixed += 1

        if fix_entry:
            old_entry = struct.unpack_from('<Q', header, 24)[0]
            f.seek(24)
            f.write(struct.pack('<Q', PHYS_ENTRY))
            print(f"  ELF entry: 0x{old_entry:016x} -> 0x{PHYS_ENTRY:016x}")

        print(f"  Fixed {fixed} PT_LOAD segment(s)")


if __name__ == '__main__':
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <elf_file> [auto|<vp_offset_hex>]")
        sys.exit(1)

    elf_path = sys.argv[1]

    if len(sys.argv) >= 3 and sys.argv[2] == 'auto':
        vp_offset = read_vp_offset_from_config(elf_path)
        print(f"  VP_OFFSET = 0x{vp_offset:016x}")
    elif len(sys.argv) >= 3:
        vp_offset = int(sys.argv[2], 16)
    else:
        vp_offset = read_vp_offset_from_config(elf_path)

    fix_elf(elf_path, vp_offset)
