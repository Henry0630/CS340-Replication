# grpc-793: same-image Linux model/application evidence, 2026-12-06

Source: [workflow 47658212497](https://github.com/Henry0630/CS340-Replication/actions/runs/47658212497),
job `grpc-793 same-image model/application (C1-C2)` (146109507009),
[artifact 15991960224](https://github.com/Henry0630/CS340-Replication/actions/runs/47658212497/artifacts/15991960224).
All six jobs passed, including all 22 offline tests (the Linux SIGQUIT test ran).

The downloaded ZIP matches GitHub's SHA-256 digest:
`b5c508bc4569500f827ffa47f92d46c0aa2f01051a4f85fd5e34e693b9dc523f`.
`manifest.json` is the original CI manifest: all 91 listed files were verified
without changing their bytes. The manifest itself is preserved as well.
`provenance.json` and this README are archival additions, not measured output.

## Actual measurements

| Workload | Buggy symptom | Fixed control | Deadlock detector | Race detector |
|---|---|---|---|---|
| Extracted model | 3/3 timeout; second-call marker and mutex stack | 3/3 completed | 3 trials: 0/3 reported | 3 trials: 0/3 reported |
| Complete application | 3/3 timeout; second-call marker and mutex stack | 3/3 completed | 3 trials: 0/3 reported | 3 trials: 0/3 reported |

The 24 JSONL rows match their stdout/stderr. All 18 buggy trials (including the
two detector arms) time out at about 10 seconds. Each has a `GracefulStop` mutex
wait stack, and none contains an automatic deadlock or data-race report. All
six fixed controls exit 0 with the oracle marker. Normal and race-instrumented
binaries are built separately; the build logs and app `BUILD_MODE=race` record
this distinction. The generated [summary](SUMMARY.md) includes every exit code.

The Python watchdog sends SIGQUIT; the Go child then exits 2. `timed_out=true`
records the watchdog event. This differs from historical `timeout` shell
wrapper exit 124 and does not mean that Go reported a deadlock.

## Exact shared environment

- Go 1.12.17, Linux/amd64, CGO=1, GOPATH mode, GOMAXPROCS=4.
- Runtime image: `sha256:3fa8a473bfd8018a85a0ba5b855ba4a6806320acfc1f41bbe1d3289b941e7579`.
- Resolved base: `debian@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e`.
- Executed PR merge checkout: `a034c3ba220c86e1d9d4c7442a76a19272aa1998`.
- PR head: `7d98d088708be65fdf4e5bbb36e8327d5e206359`.
- Kernel and GCC are recorded in `environment.json` and every trial.

Both workloads ran sequentially in one container selected by the same built
image ID. There is no evidence here of a model/application detector difference.
The historical Windows model did report a deadlock; OS and CGO still change
together in that comparison, so this does not isolate their individual effects.
One bug and three detector repeats cannot estimate the paper's coverage.
