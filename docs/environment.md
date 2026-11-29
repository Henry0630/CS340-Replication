# Environment

Everything that affects the numbers is pinned here and reproduced by
`Dockerfile` + `.github/workflows/env.yml`. `python scripts/check_env.py` prints
the same facts for whatever machine you are sitting at.

The image is **built and measured on a clean GitHub Actions runner**, not on a
student laptop: the B machine has no Docker (decision log below), and a CI run is
a better "clean machine" than any laptop — anyone, including the TA, can press
"Re-run" and get the same block. The raw measurement is committed under
`results/ci/`.

## L1 — dataset statistics (works anywhere)

| Item | Value |
|---|---|
| Python | 3.11.15 (standard library only; 3.8+ works) |
| Dataset | `bug table.xlsx`, upstream commit `f2655063a2278cff64a51121b73801eda05fdcfa` |
| Dataset sha256 | `a0e5f0103600b3c394b86cb975f403789366f0190312019fae648de0cd8e3235` |
| Host used for L1 | Windows 11 build 10.0.26300, Intel Core 5 220H (16 logical cores), 15.6 GB RAM |
| Runtime of `make tables` | < 2 s |

L1 has no dependency on the Go toolchain, so its results must be identical on
every member's machine. If they differ, the counting logic is wrong.

## L2 — reproduction and detector experiments (measured)

### Role C local evidence audit (2026-11-29)

The grpc-793 application and same-toolchain model comparison were measured on
**2026-11-22**, on Windows/amd64 with Go 1.12.17, `CGO_ENABLED=0`, GOPATH mode
and no Docker container. Image digest: **not applicable**. Their historical
logs and SHA-256 manifest are now [versioned here](../repro/grpc-793/app/evidence/2026-11-22-windows/README.md).
Old logs do not contain the later `effective-env.txt` or all newer JSONL fields;
these have not been filled in retrospectively. The November 29 mock-Docker
regression test verifies launcher arguments only, not a Go experiment.
The Linux/Go 1.12.17/CGO=1 application measurement subsequently completed in
[CI run 46227420222](https://github.com/Henry0630/CS340-Replication/actions/runs/46227420222),
with [30 archived evidence files](../repro/grpc-793/app/evidence/2026-11-29-linux/README.md).
Buggy trials: 3/3 timeout with `GracefulStop` blocked on a mutex; fixed controls:
3/3 completed; detector trial: timeout, no automatic deadlock report.

| Item | Measured application environment, 2026-11-29 |
|---|---|
| Go / OS / kernel | Go 1.12.17, Linux/amd64, `6.8.0-1073-azure` |
| Build and runtime settings | `GO111MODULE=off`, `CGO_ENABLED=1`, `GOMAXPROCS=4` |
| gcc | `(Debian 12.2.0-14+deb12u1) 12.2.0` |
| Resolved base image | `debian@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e` |
| Runtime image ID | `sha256:287dfba98c5a7d403b45d21af467a441af68b08157ee031c9886612e2ae609f9` |
| PR head / executed merge checkout | `19141d74353a1017134d48890cd8ac0371c4aa4e` / `af19f22e17d3a64b1472d80bee51e6af1afddc92` |

The base digest describes this measured build; the Dockerfile still uses a tag.
The JSONL `harness_commit` is `unknown`, so the workflow metadata and checkout
log supply that provenance. No runtime-image registry digest is available.

### Previously measured container environment

Measured 2026-11-14 by `docker/verify.sh` in CI; raw block:
`results/ci/env-L2-20261114T1116Z.md`. Re-run: Actions → *environment* →
"Re-run all jobs".

| Item | Value |
|---|---|
| Measurement host | GitHub Actions `ubuntu-22.04` runner, 4 vCPU, Docker 28.0.4 (`overlay2`) |
| Host OS / kernel | Ubuntu 22.04.5 LTS / `Linux 6.8.0-1070-azure x86_64` |
| Container OS | Debian GNU/Linux 12 (bookworm) |
| Go, main reproduction | `go1.22.4 linux/amd64` |
| Go, Extension control | `go1.21.13 linux/amd64` |
| Compiler | `gcc (Debian 12.2.0-14) 12.2.0` |
| Base image, main | `golang@sha256:0c02666907338370a3272af1b4642a184968911d2317f0bd010dcef89a081d6f` (tag `golang:1.22.4-bookworm`) |
| Base image, control | `golang@sha256:c6a5b9308b3f3095e8fde83c8bf4d68bd101fce606c1a0a1394522542509dda9` (tag `golang:1.21.13-bookworm`) |
| Image size | 944 MB (go1.22) / 934 MB (go1.21) |
| Image build time | 34 s cold, 19 s warm (go1.22); 32 s cold, 17 s warm (go1.21) |
| `GOMAXPROCS` | 4, set in the image |
| `CGO_ENABLED` | 1 (required by the race detector) |
| `GOTOOLCHAIN` | `local` — Go cannot silently swap toolchains |
| Detector flags | `-race`; the built-in deadlock detector is always on |
| Race detector verified | PASS — the build-time smoke test reports `DATA RACE` |
| Runs per bug | ≥ 3 for statistics; 100 for the Table 12 protocol |
| Wall time per reproducer | _to fill in week 3, per bug, in the README_ |

### Legacy toolchain — pre-modules upstream revisions

The paper studied 2015–2018 code, which predates Go modules: those trees expect
GOPATH + vendored dependencies and do not build with the modern toolchain above.
`docker/legacy/` pins an old compiler and reconstructs a GOPATH workspace from a
manifest, so no upstream source is ever patched by hand.

| Item | Value |
|---|---|
| Measurement | 2026-11-21, CI job `legacy` — `results/ci/legacy-20261121T0655Z.md` |
| Base image | `debian@sha256:734a72b3d6142a71993b4bc580ca01d8ca687f77a2c422d96a961d3376b179bc` (bookworm-slim) |
| Go toolchain | `go1.12.17 linux/amd64`, tarball pinned by sha256 `a53dd476129d496047487bfd53d021dd17e0c96895865a0e7d0469ce3db8c8d2` |
| Build mode | `GO111MODULE=off`, `GOPATH=/work/gopath`, `CGO_ENABLED=1` |
| Compiler | `gcc (Debian 12.2.0-14+deb12u1) 12.2.0` |
| Verified target | `github.com/boltdb/bolt` `v1.3.1` → commit `2f1ce7a837dcb8da3ec595b1dac9d0632f0f99e8` (2017-07-17), `pre-modules: yes`, **build OK** |
| Add a target | one line in `docker/legacy/manifest` (`<import-path> <ref>`); the script prints the resolved SHA so the report can cite it |

Deviation to record: the pinned toolchain (1.12.17) is newer than what the
original developers used (the bugs are from 2015–2018), because older toolchains
no longer run on a current libc/Debian. It is still pre-modules, which is what
those trees require; the exact compiler used per bug is recorded in each
`repro/<bug>/notes.md`.

### Three ways to reproduce this table

1. **CI (default, no local install):** push a change to `Dockerfile` / `docker/`,
   or run the workflow manually. The job builds both images, runs the smoke test,
   and commits the measured block to `results/ci/`.
2. **GitHub Codespaces:** open the repo → *Code* → *Codespaces* → create; the
   devcontainer installs Docker-in-Docker, then run `bash docker/verify.sh`.
3. **Your own machine with Docker:** `make verify` (= `bash docker/verify.sh
   --out results/local/env-L2-<host>.md`). Commit the file under `results/local/`;
   kernel and build times will differ from the CI row, Go/gcc/image digest must
   not. *Status: no student machine has Docker yet, so this route is unused for
   now — see the decision log.*

## Environment decision log

**Decision (2026-11-07, host B / 张歆海):** no environment is installed on the B
machine (no Go, no Docker, no WSL2). L2 is built and measured through the CI
workflow above, and interactive work uses Codespaces or a teammate's machine.

| Candidate | Decision |
|---|---|
| GitHub Actions runner (Linux) | **used** — clean machine, free, auditable log |
| GitHub Codespaces (devcontainer) | available as the interactive route |
| WSL2 + Ubuntu + native Go | not installed on host B |
| Docker Desktop on host B | **attempted and abandoned 2026-11-14**: the 595 MB installer transferred at ~55 KB/s over the available proxy and died at 69 MB (curl 56). Not required — the CI runner is the clean-machine evidence; `results/local/` stays empty until a faster link is available |
| Windows-native Go only | rejected for L2 (wrong OS semantics), fine for reading code |

## Deviations to record as we go

The report needs a table with **item / paper's setting / our setting / reason**.

| Item | Paper | Ours | Reason |
|---|---|---|---|
| Experiment host | Authors' machines, Go 1.11-era | GitHub Actions `ubuntu-22.04`, kernel 6.8 | The B machine has no Docker; the paper's metrics are counts, so the host does not change them |
| Go version | Bugs from 2015–2018 code | go1.22.4 (builds may need `-mod=mod` / API fixes) | Modern toolchain; every workaround per bug goes in `repro/<bug>/notes.md` |
| Scale | 41 bugs re-run | target 15–20 | Time; stated as a reduced scale |
| Dataset size | 85 blocking bugs | 83 blocking patches shipped upstream | Two BoltDB blocking bugs are missing from the release (see `docs/claims.md` C2) |
