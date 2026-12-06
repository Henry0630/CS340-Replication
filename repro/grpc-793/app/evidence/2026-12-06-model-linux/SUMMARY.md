# grpc-793: legacy Linux same-image comparison (C1/C2)

Measured at UTC: 2026-12-06T14:03:44+00:00

## Environment and provenance

```json
{
  "go_version": "go version go1.12.17 linux/amd64",
  "goos": "linux",
  "goarch": "amd64",
  "go111module": "off",
  "cgo_enabled": "1",
  "gomaxprocs": 4,
  "kernel": "Linux f29e7dcf9dbf 6.8.0-1073-azure #82~22.04.1-Ubuntu SMP Tue Oct 27 22:13:07 UTC 2026 x86_64 GNU/Linux",
  "gcc": "gcc (Debian 12.2.0-14+deb12u1) 12.2.0",
  "container_image": "cs340-legacy:go1.12",
  "container_image_id": "sha256:3fa8a473bfd8018a85a0ba5b855ba4a6806320acfc1f41bbe1d3289b941e7579",
  "base_image_digest": "debian@sha256:e67eeead736ff7bbe258ef088bff683635c561b1fcfefad0806c1df4ab49ce0e",
  "harness_commit": "a034c3ba220c86e1d9d4c7442a76a19272aa1998",
  "workflow_run_url": "https://github.com/Henry0630/CS340-Replication/actions/runs/47658212497",
  "buggy_commit": "7c6103d142da5fd11a36964c3a42cf698056b00b",
  "fixed_commit": "5a547ed72c09faf4050739d54caea1d51f4d276d"
}
```

## Trial summary

| Workload | Variant | Mode | Trials | Completed | Timeouts | Deadlock reports | Race reports |
|---|---|---|---:|---:|---:|---:|---:|
| model | buggy | symptom | 3 | 0 | 3 | 0 | 0 |
| model | fixed | symptom | 3 | 3 | 0 | 0 | 0 |
| model | buggy | deadlock | 3 | 0 | 3 | 0 | 0 |
| model | buggy | race | 3 | 0 | 3 | 0 | 0 |
| app | buggy | symptom | 3 | 0 | 3 | 0 | 0 |
| app | fixed | symptom | 3 | 3 | 0 | 0 | 0 |
| app | buggy | deadlock | 3 | 0 | 3 | 0 | 0 |
| app | buggy | race | 3 | 0 | 3 | 0 | 0 |

## Every trial

| Workload | Variant | Mode | Trial | Exit | Timeout | Deadlock | Race | Status |
|---|---|---|---:|---:|---|---|---|---|
| model | buggy | symptom | 1 | 2 | True | False | False | timeout |
| model | buggy | symptom | 2 | 2 | True | False | False | timeout |
| model | buggy | symptom | 3 | 2 | True | False | False | timeout |
| model | fixed | symptom | 1 | 0 | False | False | False | completed |
| model | fixed | symptom | 2 | 0 | False | False | False | completed |
| model | fixed | symptom | 3 | 0 | False | False | False | completed |
| model | buggy | deadlock | 1 | 2 | True | False | False | timeout |
| model | buggy | deadlock | 2 | 2 | True | False | False | timeout |
| model | buggy | deadlock | 3 | 2 | True | False | False | timeout |
| model | buggy | race | 1 | 2 | True | False | False | timeout |
| model | buggy | race | 2 | 2 | True | False | False | timeout |
| model | buggy | race | 3 | 2 | True | False | False | timeout |
| app | buggy | symptom | 1 | 2 | True | False | False | timeout |
| app | buggy | symptom | 2 | 2 | True | False | False | timeout |
| app | buggy | symptom | 3 | 2 | True | False | False | timeout |
| app | fixed | symptom | 1 | 0 | False | False | False | completed |
| app | fixed | symptom | 2 | 0 | False | False | False | completed |
| app | fixed | symptom | 3 | 0 | False | False | False | completed |
| app | buggy | deadlock | 1 | 2 | True | False | False | timeout |
| app | buggy | deadlock | 2 | 2 | True | False | False | timeout |
| app | buggy | deadlock | 3 | 2 | True | False | False | timeout |
| app | buggy | race | 1 | 2 | True | False | False | timeout |
| app | buggy | race | 2 | 2 | True | False | False | timeout |
| app | buggy | race | 3 | 2 | True | False | False | timeout |

## Interpretation limits

- Deadlock and data-race reports are separate measurements. Neither is inferred from an exit code alone.
- Watchdog SIGQUIT stacks are not automatic deadlock reports. The child's exit code and timeout flag are separate.
- Both workloads share one built image, Go version, CGO setting and scheduler limit.
- Windows results are historical; OS and CGO still differ together across Windows and Linux.
- Three repeats of one bug do not estimate detector coverage or a population success rate.
- The legacy base tag and apt packages can drift; this run records its resolved base digest and built image ID.

Validation: PASS
