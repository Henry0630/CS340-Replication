# Extension: loop capture under two language versions

- runner: GitHub Actions ubuntu-22.04; toolchain: `go1.22.4` installed by setup-go
- workflow run: 47645003716, commit 017e25fd904cc4c7c508455df5c6da2552f2ac14
- source: `ext/loopcapture/main.go`, identical in both arms
- single factor: the module's `go` directive, which selects the loop-variable semantics

| arm | trial | module go directive | runtime | distinct values | observed | verdict |
|---|---|---|---|---|---|---|
| go1.21 | 1 | 1.21 | go1.22.4 | 1 | `8,8,8,8,8,8,8,8` | captured |
| go1.21 | 2 | 1.21 | go1.22.4 | 1 | `8,8,8,8,8,8,8,8` | captured |
| go1.21 | 3 | 1.21 | go1.22.4 | 1 | `8,8,8,8,8,8,8,8` | captured |
| go1.22 | 1 | 1.22 | go1.22.4 | 8 | `0,1,2,3,4,5,6,7` | per-iteration |
| go1.22 | 2 | 1.22 | go1.22.4 | 8 | `0,1,2,3,4,5,6,7` | per-iteration |
| go1.22 | 3 | 1.22 | go1.22.4 | 8 | `0,1,2,3,4,5,6,7` | per-iteration |
