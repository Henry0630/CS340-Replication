# Week-three results: application-level vs extracted model

Owner: Haotong Xie (1230022122), role C.

## Supplement C1/C2: same-image comparison (2026-12-06)

**Completed and measured.** [CI run 47658212497](https://github.com/Henry0630/CS340-Replication/actions/runs/47658212497)
passed all six jobs and all 22 offline tests. The new `grpc-793-model-legacy`
job ran both the extracted model and complete application in **one built Linux
Go 1.12.17 image**, with `CGO_ENABLED=1`, `GO111MODULE=off`, `GOMAXPROCS=4`
and a 10-second watchdog. The measured image ID is
`sha256:3fa8a473bfd8018a85a0ba5b855ba4a6806320acfc1f41bbe1d3289b941e7579`.

### Three-group comparison

| Workload / measurement date | Environment | Buggy symptom | Fixed control | Deadlock detector | Race detector |
|---|---|---|---|---|---|
| Windows extracted model / 2026-11-22 (historical) | Go 1.12.17, Windows/amd64, CGO=0 | 3/3 deadlock reports | 3/3 completed | 1 trial: 1/1 reported | Not run |
| Linux extracted model / 2026-12-06 | Go 1.12.17, Linux/amd64, CGO=1; shared image above | 3/3 timeouts with mutex-wait stacks | 3/3 completed | **3 trials: 0/3 reported** | **3 trials: 0/3 reported** |
| Linux complete application / 2026-12-06 | Same container and image as the Linux model | 3/3 timeouts with mutex-wait stacks | 3/3 completed | **3 trials: 0/3 reported** | **3 trials: 0/3 reported** |

The Windows row comes from the [original comparison log](grpc-793/app/evidence/2026-11-22-windows/comparison/summary.txt).
Its one detector trial remains one; it was not rerun or relabelled as three.
The new [Linux archive](grpc-793/app/evidence/2026-12-06-model-linux/README.md)
contains 24 trial records: for each workload, three buggy symptom trials,
three fixed controls, three normal-build deadlock trials and three separately
compiled `-race` trials. The [generated per-trial summary](../results/ci/model-legacy-20261206T1400Z.md)
records every exit code, timeout, deadlock flag and race flag. All 91 files in
the CI manifest and the downloaded ZIP digest were verified before archival.

### What the new evidence supports

The extracted model and complete application agree under the controlled Linux
image: the mutex bug triggers, the upstream fix completes, and neither detector
reports within the observation window. This closes the previously unmeasured
same-image comparison and repeats **both** application and model detector arms
three times. It supports an observed cross-environment difference relative to
the historical Windows model, but OS and CGO still differ together; neither
factor is isolated as the cause. The race arm tests for data races, not whether
the deadlock exists. Three repeats of one bug do not establish the paper's
detector coverage or a general detection probability.

The watchdog sends SIGQUIT to collect stacks; the new runner records the Go
child's exit code 2 and `timed_out=true` separately. Historical shell-wrapper
exit 124 and the new child exit 2 both accompany watchdog timeouts and must not
be interpreted as different automatic detector outcomes. Fixed controls exit 0.

Protocol and replay commands: [LEGACY-COMPARISON.md](grpc-793/LEGACY-COMPARISON.md).
The existing Go 1.22 model workflow and historical results below are retained.

### Separate team extension update

B has also published a [December 6 loop-capture measurement](../results/ext/loopcapture-20261206T1140Z.md):
one Go 1.22.4 toolchain, with the module language directive varied between
1.21 and 1.22. This supersedes the historical pending status below for that
team experiment. C's C1/C2 mutex trials are separate and do not claim authorship
of B's extension or a two-compiler-version experiment.

## Final-week update (2026-11-23 to 2026-11-29)

### 1. Target bug

The target remains `grpc/grpc-go#793`: calling `GracefulStop()` twice can
self-deadlock on the server mutex. The upstream repository is
<https://github.com/grpc/grpc-go>. The buggy checkout is
`7c6103d142da5fd11a36964c3a42cf698056b00b`; the fixed control is
`5a547ed72c09faf4050739d54caea1d51f4d276d`. The application harness imports the
real grpc package and calls `grpc.NewServer()`, rather than copying the method.
It exercises shutdown without listeners or active RPCs, not production traffic.

### 2. Attempt and evidence

Source retrieval, dependency resolution, compilation, and local execution
completed on **2026-11-22**, using Windows/amd64, Go 1.12.17, GOPATH mode and
`CGO_ENABLED=0`. The recorded outcomes are buggy 3/3 deadlocks, fixed 3/3 normal
completions, and one detector trial reporting a deadlock. These are historical
measurements, not new November 29 runs. This week's work audits and publishes
the previously ignored logs in the [evidence archive](grpc-793/app/evidence/2026-11-22-windows/README.md).
The Linux measurement completed on November 29 in
[CI run 46227420222](https://github.com/Henry0630/CS340-Replication/actions/runs/46227420222):
buggy 3/3 timeouts with mutex-blocked stacks, fixed 3/3 completions, and no
automatic deadlock report in the one detector trial. Its
[30-file evidence archive](grpc-793/app/evidence/2026-11-29-linux/README.md) is separate.

### 3. Current obstacle and next reproducible step

The Docker launcher consumes its arguments with `shift`, then originally
passed the now-empty `"$@"` into the container. A mock-Docker check on November 29
confirmed that `--variant`, `--mode`, `--runs`, `--timeout`, and `--output` were
all missing from the forwarded command. This is a launcher defect, not an
upstream dependency/build failure. The launcher now preserves the argument array
before parsing and forwards it unchanged. The regression test reproduced the
failure in all three run configurations before the fix; it needs neither Docker nor Go.
After the fix, all 14 tests pass with `python -m unittest discover -s tests -v`.
The repaired `grpc-793-app` CI job has now completed and its logs and image ID
are archived. Reproduce it by opening/updating a PR, or using manual dispatch;
a branch push triggers it only when an open PR exists (or the branch is main).
At the November 29 cutoff, the next unmeasured comparison was the extracted
model inside the same Linux Go 1.12.17 image. The December 6 supplement above
now supplies that measurement; the historical cross-environment rows alone do not.

### 4. Extension status

**Protocol defined, runs pending.** Go 1.21.13 and Go 1.22.4 images have environment
measurements, but neither has recorded results for the planned loop-capture
comparison. Environment smoke tests do not count as extension experiments.
The next step is to select a loop-capture workload, keep its source/input fixed,
record the effective language version and compiler settings, and run both arms.
The mutex bug `grpc-793` is not that workload. No extension outcome is claimed;
Claim 3 also remains inconclusive because one application-level bug cannot
establish the paper's detector coverage.

## Historical week-three experiment (2026-11-22)

Scope: one blocking bug, `grpc-793` (row 79 of the blocking sheet; fixing commit
`5a547ed72c09faf4050739d54caea1d51f4d276d`, pre-fix checkout
`7c6103d142da5fd11a36964c3a42cf698056b00b`). Two workloads are compared:

- **application-level** (`repro/grpc-793/app/`, `workload_kind:
  original_application`): the complete upstream grpc-go tree is built in GOPATH
  mode and the workload calls `GracefulStop()` twice on a real `grpc.NewServer()`.
- **extracted model** (`repro/grpc-793/harness/`, week two): the `GracefulStop`
  body copied out of the same revision.

No number in this document is an estimate: every row below was produced by a
command and checked in its recorded output (`runs.jsonl` for the
application-level rows; the extracted-model re-run logged one summary line per
trial). The November 22 logs are now preserved in the
[versioned evidence archive](grpc-793/app/evidence/2026-11-22-windows/README.md).

## Status

The canonical run completed on **2026-11-29** in `.github/workflows/repro.yml`
job `grpc-793-app`, using `cs340-legacy:go1.12` on Linux with `CGO_ENABLED=1`.
The default build pins Go 1.12.17 and verifies the toolchain archive checksum.
The Dockerfile selects the Debian base by the `debian:bookworm-slim` tag;
the resolved digest for this run is recorded below. The Windows rows remain
the historical November 22 pre-validation measurements.

## Measured rows

| Workload | Environment | Buggy symptom | Fixed control | Detector trial |
|---|---|---|---|---|
| complete application | local pre-validation: Windows/amd64, Go 1.12.17, `CGO_ENABLED=0`, GOPATH mode | **3/3** `deadlock_reported` (exit 2) | **3/3** `completed` with `ORACLE:` | **1/1** `deadlock_reported` (detector fired) |
| extracted model | same local toolchain: Go 1.12.17, Windows/amd64, `CGO_ENABLED=0` | **3/3** `deadlock_reported` (exit 2) | **3/3** `completed` with `ORACLE:` | **1/1** `deadlock_reported` (detector fired) |
| extracted model (week two) | CI image `cs340-repro:go1.22`, Go 1.22.4, Linux, `CGO_ENABLED=1` | **3/3** `timeout` after 10 s, no runtime report | **3/3** `completed` | **1/1** no runtime deadlock report |
| complete application (canonical, 2026-11-29) | `cs340-legacy:go1.12`, Go 1.12.17, Linux, `CGO_ENABLED=1` | **3/3** timeout at 10 s; SIGQUIT shows `GracefulStop` blocked on mutex | **3/3** completed with `ORACLE:` | **1 trial:** timeout, no automatic deadlock report |

The third row is the week-two measurement copied from
[`week2-results.md`](week2-results.md); it is the only row produced in the
pinned Go 1.22.4 image. Comparing it with the local rows changes the Go
version, the operating system, and the CGO setting at the same time, so the
difference cannot be attributed to a single factor.

## Local pre-validation commands

The working machine has no Docker, so the runner was executed in its
in-container mode against Go 1.12.17 for Windows:

```sh
export PATH=/path/to/go1.12.17/go/bin:$PATH
export CS340_IN_CONTAINER=1 CGO_ENABLED=0
bash repro/grpc-793/app/reproduce.sh --variant buggy --mode symptom \
  --runs 3 --timeout 10 --output <scratch>/app-buggy
bash repro/grpc-793/app/reproduce.sh --variant fixed --mode symptom \
  --runs 3 --timeout 10 --output <scratch>/app-fixed
bash repro/grpc-793/app/reproduce.sh --variant buggy --mode deadlock \
  --runs 1 --timeout 10 --output <scratch>/app-detector
```

`build.sh` resolved and verified the pinned commits
(`grpc-go 7c6103d142da5fd11a36964c3a42cf698056b00b`,
`golang.org/x/net 6a513affb38dc9788b449d59ffed099b8de18fa0`,
`github.com/golang/protobuf c3cefd437628a0b7d31b34fe44b3a7a540e98527`) and the
build log records each resolution. The workload reached the second
`GracefulStop` and the runtime printed:

```text
fatal error: all goroutines are asleep - deadlock!
...
google.golang.org/grpc.(*Server).GracefulStop(...)
	.../google.golang.org/grpc/server.go:801
main.main()
	.../cs340/grpc793/main.go:25
```

Wall times: buggy 1.198 s / 0.174 s / 0.164 s; fixed 0.270 s / 0.152 s /
0.149 s; detector 1.049 s. The logs do not isolate the cause of the first-trial
timing difference; no performance conclusion is drawn from these durations.

The extracted model was rebuilt under the same Go 1.12.17 toolchain by copying
`repro/grpc-793/harness/{buggy,fixed}/main.go` into a GOPATH and running the
same trials: buggy 3/3 `deadlock_reported`, fixed 3/3 `completed`, detector 1/1
`deadlock_reported`.

## What the comparison shows

1. **The application-level workload works.** The complete 2016 grpc-go revision
   builds with Go 1.12.17 once the pre-modules dependency layer is pinned, and
   the second `GracefulStop` call reproduces the deadlock with a runtime stack
   pointing at `server.go` — the same file the upstream fix changes.
2. **Under the same Windows / Go 1.12.17 / CGO=0 environment the two workloads
   agree.** Both reported the global deadlock in 3/3 trials, so for this bug the
   extraction did not change the outcome in that environment. The week-two row
   changes the Go version (1.22.4 instead of 1.12.17), the operating system
   (Linux instead of Windows), and the CGO setting (1 instead of 0) at once, and
   additionally runs in a container; the data cannot identify which factor
   caused the difference. It is a confounded cross-week comparison, not evidence
   about extraction alone.
3. **This is one bug, not coverage.** Nothing here estimates the paper's Table 8
   ratio (2 of 21 blocking bugs detected). The application-level row is a single
   observation; the coverage question stays unmeasured.
4. **The Linux application symptom reproduces, while its detector does not fire.**
   The second call is reached, the watchdog's stack points to `server.go:801`,
   and the fixed control returns. Compared with the Windows application rows,
   Go is the same but OS, CGO, and containerization differ; no causal attribution
   is possible. The existing Linux extracted-model row additionally uses a
   different Go version, so it is not a controlled extraction comparison.

## Environment differences to report

| Item | Week-two extracted CI | Week-three local pre-validation | Canonical application (2026-11-29) |
|---|---|---|---|
| Go | 1.22.4 | 1.12.17 | 1.12.17 |
| OS / kernel | ubuntu-latest (Linux) | Windows/amd64 | Debian bookworm-slim, Linux |
| `CGO_ENABLED` | 1 | 0 | 1 |
| image | `cs340-repro:go1.22` | none (host binary) | `cs340-legacy:go1.12`; resolved base and runtime ID below |
| source | extracted `GracefulStop` body | complete `grpc-go@7c6103d` | complete `grpc-go@7c6103d` |
| dependency layer | none (stdlib only) | `deps.lock` (x/net + protobuf) | `deps.lock` (x/net + protobuf) |
| container | yes | no | yes |

The local pre-validation differs from the canonical row in OS, cgo, and the
absence of the container; those differences are recorded rather than assumed
away. The week-two row differs from both local rows in Go version, OS and CGO
simultaneously; no single-factor attribution is claimed. The
[legacy CI measurement on 2026-11-21](../results/ci/legacy-20261121T0655Z.md)
recorded `debian@sha256:734a72b3d6142a71993b4bc580ca01d8ca687f77a2c422d96a961d3376b179bc`.
The November 29 application run resolved the newer base
`debian@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e`.
Its runtime image ID is
`sha256:287dfba98c5a7d403b45d21af467a441af68b08157ee031c9886612e2ae609f9`.
These identify different objects and must not be interchanged.

## Canonical evidence (measured 2026-11-29)

On a pull request (or a main-branch push/manual dispatch), the `grpc-793-app` job builds
`docker/legacy/Dockerfile`, runs the three invocations above inside
`cs340-legacy:go1.12`, and uploads the `week3-grpc-793-application` workflow
artifact. The artifact keeps only `runs.jsonl`, `build.log`,
`effective-env.txt`, and the per-trial stdout, stderr, and stack files; the
staged dependency tree and compiled binaries are not archived. Run
`46227420222`, artifact `15295584835`, produced the canonical row above.
The downloaded ZIP digest was verified and all 30 files are preserved in the
[Linux archive](grpc-793/app/evidence/2026-11-29-linux/README.md).
The JSONL `harness_commit` is `unknown`; the workflow head is `19141d7`, and
the job checkout log identifies merge revision `af19f22`. This provenance gap
in the per-trial field is disclosed rather than overwritten.

## Deviations

- The pre-fix checkout is the first parent of the fixing commit; the fixed
  control is the fixing commit itself. The grpc-go tree is 2016 code and has no
  `go.mod`; the pinned dependency layer is the newly documented layer in
  `repro/grpc-793/app/deps.lock`, not a modification of upstream files.
- The pinned legacy toolchain (Go 1.12.17) is newer than the original
  developers' toolchain (2016), which is recorded with every trial.
- No other blocking bug was attempted this week; the comparison intentionally
  uses one bug end-to-end rather than many bugs superficially.
