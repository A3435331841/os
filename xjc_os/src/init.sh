#!/bin/busybox sh

# OS Kernel Competition 2026 - Auto Test Runner
# Usage: set TEST_GROUP in CMDLINE to run a specific group, or "all" for all

export PATH="/musl:/glibc:/"
export HOME=/
export LD_LIBRARY_PATH="/musl/lib:/glibc/lib:/lib:/usr/lib:/lib64:/usr/lib64:."

# Install busybox applets (best-effort)
/musl/busybox --install -s /musl 2>/dev/null
[ -f /glibc/busybox ] && /glibc/busybox --install -s /glibc 2>/dev/null

B=/musl/busybox

# Set up essential directories
$B mkdir /lib 2>/dev/null
$B mkdir /bin 2>/dev/null
$B mkdir /tmp 2>/dev/null
$B mkdir /var 2>/dev/null
$B mkdir /var/tmp 2>/dev/null
# /bin/sh -> busybox
$B ln -sf /musl/busybox /bin/sh 2>/dev/null
$B ln -sf /musl/busybox /bin/busybox 2>/dev/null

$B echo "#### OS COMP TEST GROUP START os-selftest ####"
$B echo "Kernel boot OK, TEST_GROUP=${TEST_GROUP:-all}"
$B echo "#### OS COMP TEST GROUP END os-selftest ####"

setup_ld() {
    # $1: lib directory path (e.g. /musl/lib or /glibc/lib)
    # $2: dynamic linker file within that dir (e.g. libc.so or ld-linux-riscv64-lp64d.so.1)
    libdir=$1
    ldfile=$2
    [ -f "$libdir/$ldfile" ] || { $B echo "ERROR: ld not found: $libdir/$ldfile"; return 1; }

    # Link the dynamic interpreter to /lib
    $B rm -f /lib/ld-linux-riscv64-lp64d.so.1 2>/dev/null
    $B ln -sf "$libdir/$ldfile" /lib/ld-linux-riscv64-lp64d.so.1 2>/dev/null
    $B echo "  ld: $libdir/$ldfile -> /lib/ld-linux-riscv64-lp64d.so.1"

    # Create symlinks for commonly needed shared libraries
    # musl: all symbols are in libc.so, so link expected names to libc.so
    # glibc: provide what's missing by linking to libc.so.6 / libc.so
    for lib in libpthread.so.0 libpthread.so libm.so.6 libm.so librt.so.1 librt.so libdl.so.2 libdl.so libcrypt.so.1 libcrypt.so libutil.so.1 libutil.so libresolv.so.2 libresolv.so; do
        if [ ! -f "$libdir/$lib" ]; then
            if [ "$ldfile" = "libc.so" ]; then
                # musl: link to libc.so
                $B ln -sf libc.so "$libdir/$lib" 2>/dev/null
            elif [ -f "$libdir/libc.so.6" ]; then
                # glibc: link to libc.so.6 as fallback (best effort)
                $B ln -sf libc.so.6 "$libdir/$lib" 2>/dev/null
            elif [ -f "$libdir/libc.so" ]; then
                $B ln -sf libc.so "$libdir/$lib" 2>/dev/null
            fi
        fi
    done

    # Also link libgcc_s.so.1 if we can find it (needed for pthread_cancel)
    if [ ! -f "$libdir/libgcc_s.so.1" ] && [ -f "$libdir/libc.so" ]; then
        $B ln -sf libc.so "$libdir/libgcc_s.so.1" 2>/dev/null
    fi
}

run_one_dir() {
    dir=$1
    prefix=$2
    libdir=$3
    ldfile=$4
    [ ! -d "$dir" ] && return
    setup_ld "$libdir" "$ldfile"
    cd "$dir"
    for script in "${prefix}"*_testcode.sh; do
        [ ! -f "$script" ] && { cd /; return; }
        ./busybox echo ">>> Running $script"
        ./busybox sh "$script"
        ./busybox echo ">>> Finished $script"
    done
    cd /
}

case "${TEST_GROUP:-all}" in
    all)
        run_one_dir /musl "" /musl/lib libc.so
        run_one_dir /glibc "" /glibc/lib ld-linux-riscv64-lp64d.so.1
        ;;
    basic|busybox|libctest|libcbench|lua|iozone|iperf|lmbench|netperf|cyclictest|unixbench|ltp)
        run_one_dir /musl "$TEST_GROUP" /musl/lib libc.so
        run_one_dir /glibc "$TEST_GROUP" /glibc/lib ld-linux-riscv64-lp64d.so.1
        ;;
    scene)
        [ -f /musl/scene_testcode.sh ] && { setup_ld /musl/lib libc.so; cd /musl; ./busybox sh scene_testcode.sh; cd /; }
        [ -f /glibc/scene_testcode.sh ] && { setup_ld /glibc/lib ld-linux-riscv64-lp64d.so.1; cd /glibc; ./busybox sh scene_testcode.sh; cd /; }
        ;;
    *)
        $B echo "Unknown TEST_GROUP: $TEST_GROUP"
        $B echo "Available: basic busybox libctest libcbench lua iozone iperf lmbench netperf cyclictest unixbench ltp scene all"
        ;;
esac

/musl/busybox poweroff -f
