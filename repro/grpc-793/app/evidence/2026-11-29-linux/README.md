# grpc-793: measured Linux application run, 2026-11-29

Source: [workflow run 46227420222](https://github.com/Henry0630/CS340-Replication/actions/runs/46227420222),
job `repro-grpc-793-application` (141235488837),
[artifact 15295584835](https://github.com/Henry0630/CS340-Replication/actions/runs/46227420222/artifacts/15295584835).
All five workflow jobs succeeded, including the 14-test offline suite.
The ZIP SHA-256 was verified against GitHub's artifact digest:
`441bb39a2697bc30cd18a678e510eee6cad36cf5ab87b7bc7b283baa45edfb68`.
The 30 extracted evidence files are unmodified; per-file hashes are in `manifest.json`.

## Measured results

| Invocation | Count | Result | Exit | Duration per trial |
|---|---:|---|---:|---|
| buggy, symptom | 3 | timeout | 124 | 10.004 s |
| fixed, symptom | 3 | completed, `ORACLE:` present | 0 | 0.009 s |
| buggy, deadlock detector | 1 | timeout; `detector_detected=false` | 124 | 10.004 s |

All buggy stdout files reach `WORKLOAD: second GracefulStop`. SIGQUIT stacks
show goroutine 1 blocked in `sync.(*Mutex).Lock`, called by
`google.golang.org/grpc.(*Server).GracefulStop` at `server.go:801`.
The watchdog produced the SIGQUIT stacks; they are not automatic deadlock
detector reports. No buggy stderr contains `all goroutines are asleep - deadlock!`.
The same harness with the upstream fixing commit returns in all three trials.

## Environment and provenance

- Go 1.12.17, Linux/amd64, kernel `6.8.0-1073-azure`.
- `GO111MODULE=off`, `CGO_ENABLED=1`, `GOMAXPROCS=4`.
- gcc `(Debian 12.2.0-14+deb12u1) 12.2.0`.
- Runtime image ID: `sha256:287dfba98c5a7d403b45d21af467a441af68b08157ee031c9886612e2ae609f9`.
- Resolved base: `debian@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e`.
- PR head: `19141d74353a1017134d48890cd8ac0371c4aa4e`.
- Executed GitHub PR merge checkout, verified in the job checkout log:
  `af19f22e17d3a64b1472d80bee51e6af1afddc92`.

The per-trial `harness_commit` field is `unknown`; preserve that limitation.
The workflow's head and checkout log supply the revision provenance externally.
The Dockerfile uses a base tag, so the measured digest above describes this run
and does not guarantee that a future rebuild resolves to the same base.
`container_digest=null` is retained: the local runtime image ID and the resolved
base digest are available, but no published runtime-image registry digest is claimed.

The [November 22 Windows archive](../2026-11-22-windows/README.md) reported
automatic deadlock detection with the same Go version and `CGO_ENABLED=0`.
OS, CGO, and containerization change together here, so this comparison cannot
attribute the difference to one factor. There is no same-environment Linux
Go 1.12 application-versus-extracted-model trial in this artifact.
One bug does not establish Table 8 coverage; no extension result is implied.
