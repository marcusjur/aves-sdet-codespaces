#!/usr/bin/env bash
# Optional rebuild on Linux x86_64 with gcc, make, libc-dev and zlib1g-dev.
set -euo pipefail
cd "$(dirname "$0")/.."
build_dir=$(mktemp -d)
trap 'rm -rf "$build_dir"' EXIT
tar xzf vendor/bwa-0.7.18.tar.gz -C "$build_dir"
make -C "$build_dir/bwa-0.7.18" -j2 LDFLAGS=-static LIBS='-lm -lz -lrt -lpthread'
strip "$build_dir/bwa-0.7.18/bwa"
cp "$build_dir/bwa-0.7.18/bwa" bin/bwa-linux-x86_64
echo 'Binary rebuilt. Refresh its entry in SHA256SUMS.json after review.'
