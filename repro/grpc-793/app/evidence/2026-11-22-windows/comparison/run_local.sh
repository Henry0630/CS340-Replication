#!/usr/bin/env bash
# Local (non-canonical) pre-validation for week 3 C.
# Host: Windows/amd64, Go 1.12.17, CGO_ENABLED=0, GOPATH mode.
set -u
ROOT=/f/workspace/.tmp
GO="$ROOT/go1.12.17/go/bin/go.exe"
export GO111MODULE=off GOTMPDIR='F:\workspace\.tmp\gotmp' GOCACHE='F:\workspace\.tmp\gocache' CGO_ENABLED=0 GOOS=windows GOARCH=amd64
OUT="$ROOT/week3-local"
mkdir -p "$OUT"/app "$OUT"/extracted

build() { # gopath pkg out
    local gopath="$1" pkg="$2" bin="$3" binw
    binw=$(cygpath -w "$bin")
    GOPATH="$gopath" "$GO" build -o "$binw" "$pkg" >"$OUT/build-$(basename "$bin").log" 2>&1
    echo "build $pkg rc=$?"
}

# --- extracted model under the same toolchain (Go 1.12.17) ---
GX='F:\workspace\.tmp\gopath-extracted'
GXU=/f/workspace/.tmp/gopath-extracted
mkdir -p "$GXU/src/cs340/extracted-buggy" "$GXU/src/cs340/extracted-fixed"
cp /f/workspace/OS/CS340-Replication/repro/grpc-793/harness/buggy/main.go "$GXU/src/cs340/extracted-buggy/main.go"
cp /f/workspace/OS/CS340-Replication/repro/grpc-793/harness/fixed/main.go "$GXU/src/cs340/extracted-fixed/main.go"
for d in gopath-buggy gopath-fixed; do cp -r "$ROOT/$d/src/golang.org" "$GXU/src/" 2>/dev/null; done
build "$GX" cs340/extracted-buggy "$OUT/bin-extracted-buggy.exe"
build "$GX" cs340/extracted-fixed "$OUT/bin-extracted-fixed.exe"

run_trial() { # label exe timeout
    local label="$1" exe="$2" to="${3:-10}"
    local dir="$OUT/$label"
    mkdir -p "$dir"
    local s e dur rc status
    s=$(date +%s%N)
    /usr/bin/timeout -s QUIT --kill-after=2s "${to}s" "$exe" >"$dir/stdout.log" 2>"$dir/stderr.log"
    rc=$?
    e=$(date +%s%N)
    dur=$(awk -v s="$s" -v e="$e" 'BEGIN{printf "%.3f", (e-s)/1000000000}')
    status=completed
    if [ "$rc" -eq 124 ] || [ "$rc" -eq 137 ]; then status=timeout
    elif grep -q 'all goroutines are asleep - deadlock!' "$dir/stderr.log"; then status=deadlock_reported
    elif [ "$rc" -ne 0 ]; then status=unexpected_failure
    elif ! grep -q '^ORACLE:' "$dir/stdout.log"; then status=inconclusive
    fi
    printf '%s rc=%s status=%s wall_s=%s\n' "$label" "$rc" "$status" "$dur" >>"$OUT/summary.txt"
    echo "$label rc=$rc status=$status wall=${dur}s"
}

: >"$OUT/summary.txt"
for i in 1 2 3; do
    run_trial "app-buggy-$i" "$ROOT/bin/grpc793-buggy.exe"
    run_trial "app-fixed-$i" "$ROOT/bin/grpc793-fixed.exe"
    run_trial "extracted-buggy-$i" "$OUT/bin-extracted-buggy.exe"
    run_trial "extracted-fixed-$i" "$OUT/bin-extracted-fixed.exe"
done
run_trial "app-detector-1" "$ROOT/bin/grpc793-buggy.exe"
run_trial "extracted-detector-1" "$OUT/bin-extracted-buggy.exe"
echo "== summary =="
cat "$OUT/summary.txt""
