# Same-image legacy comparison (C1/C2)

The `grpc-793-model-legacy` job in `.github/workflows/repro.yml` builds one
Linux/amd64 Go 1.12.17 image and runs both the extracted model and complete
upstream application by its immutable built image ID. CGO is enabled,
`GO111MODULE=off`, `GOMAXPROCS=4`, with a 10-second watchdog for every trial.

For **each** workload, run buggy symptom x3, fixed control x3, buggy normal-build
deadlock detection x3, and buggy `-race` x3: 24 trials in total. Normal symptom
and deadlock runs reuse the same binary; race runs use a separate instrumented
binary. The race arm is supplementary, not a test of whether races cause this
mutex self-deadlock. Model and application retain their original harnesses
(three vs two requested shutdown calls; both buggy workloads stop at call two).

`legacy_compare.py` is a separate stdlib runner so the existing Go 1.22 model
workflow remains intact. Model builds use plain `go build` in GOPATH mode,
without newer `-trimpath`/`-buildvcs` flags. Application builds reuse `app/build.sh`
with the optional third argument `race`; upstream and dependency revisions
remain pinned and their sources unmodified. The image explicitly installs
Python 3 for evidence serialization.

## Run

```bash
docker build -f docker/legacy/Dockerfile -t cs340-legacy:go1.12 .
IMAGE_ID=$(docker image inspect cs340-legacy:go1.12 --format '{{.Id}}')
BASE_DIGEST=$(docker image inspect debian:bookworm-slim --format '{{index .RepoDigests 0}}')
SOURCE_COMMIT=$(git rev-parse HEAD)
docker run --rm -v "$PWD:/repo" -w /repo \
  -e CS340_IMAGE_REF=cs340-legacy:go1.12 \
  -e CS340_IMAGE_ID="$IMAGE_ID" -e CS340_BASE_DIGEST="$BASE_DIGEST" \
  -e CS340_SOURCE_COMMIT="$SOURCE_COMMIT" \
  "$IMAGE_ID" python3 repro/grpc-793/legacy_compare.py \
  --runs 3 --timeout 10 --output results/raw/grpc-793/legacy-comparison
```

Use a new output directory for each run. CI uploads the full text evidence as
`grpc-793-model-legacy-comparison`, including build logs, environment, 24 JSONL
rows, stdout/stderr/stacks, generated summary and SHA-256 manifest. Download
that artifact, verify its manifest, then publish an unchanged copy under
`app/evidence/<date>-model-linux/` and its summary under
`results/ci/model-legacy-<timestamp>.md`.

## Reading the results

Every row records the actual child exit code **and** whether the watchdog
expired. SIGQUIT often causes Go to exit 2; it is not the shell `timeout`
wrapper's 124 code. Automatic deadlock reports require the full runtime fatal
message. Race reports require `WARNING: DATA RACE`. Both flags are preserved
even if a timeout later occurs. A timeout is accepted as the intended trigger
only with the second-call marker and a `GracefulStop` mutex-wait stack.

Validation requires all 24 trials, the intended buggy trigger, and successful
fixed controls. It does **not** require zero detector reports or a predetermined
comparison outcome. Setup/build failures do not count as detector misses.

The base tag and apt packages are not immutable across builds; the resolved
base digest and built image ID are recorded. Comparing both workloads within
this one image controls that drift. Historical Windows comparisons still
change OS and CGO together, so they cannot isolate either factor. These repeats
do not estimate the paper's application-level detector coverage.
