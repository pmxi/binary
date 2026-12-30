#!/bin/sh
# Run a compiled program on a bare, emulated RISC-V computer.
# Usage: ./run.sh h.bin
# To quit the emulator: press Ctrl-A, then X.

if [ $# -ne 1 ]; then
  echo "usage: ./run.sh program.bin" >&2
  exit 1
fi

case "$1" in
  *.bits) echo "error: $1 is source code. Compile it with bits.py first." >&2; exit 1 ;;
esac

if [ ! -f "$1" ]; then
  echo "error: no such file: $1" >&2
  exit 1
fi

exec qemu-system-riscv64 -machine virt -bios none -nographic \
  -device loader,file="$1",addr=0x80000000,force-raw=on
