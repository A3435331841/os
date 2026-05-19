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
$B echo "#### OS COMP TEST GROUP START os-selftest ####"
$B echo "Kernel boot OK, TEST_GROUP=${TEST_GROUP:-all}"
$B echo "#### OS COMP TEST GROUP END os-selftest ####"

run_one_dir() {
    dir=$1
    prefix=$2
    [ ! -d "$dir" ] && return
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
        run_one_dir /musl ""
        run_one_dir /glibc ""
        ;;
    basic|busybox|libctest|libcbench|lua|iozone|iperf|lmbench|netperf|cyclictest|unixbench|ltp)
        run_one_dir /musl "$TEST_GROUP"
        run_one_dir /glibc "$TEST_GROUP"
        ;;
    scene)
        [ -f /musl/scene_testcode.sh ] && { cd /musl; ./busybox sh scene_testcode.sh; cd /; }
        [ -f /glibc/scene_testcode.sh ] && { cd /glibc; ./busybox sh scene_testcode.sh; cd /; }
        ;;
    *)
        $B echo "Unknown TEST_GROUP: $TEST_GROUP"
        $B echo "Available: basic busybox libctest libcbench lua iozone iperf lmbench netperf cyclictest unixbench ltp scene all"
        ;;
esac

/musl/busybox poweroff -f
