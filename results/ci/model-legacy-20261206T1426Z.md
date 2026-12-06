# Extracted model of grpc-793 in the legacy Linux image

- image: `cs340-legacy:go1.12` from `docker/legacy/Dockerfile` (Go 1.12.17, Debian 12)
- runner: GitHub Actions ubuntu-22.04, workflow run 47660755036, commit d8d175c2a418ebe11a0a1f0337a4a354b39cf2d9
- workload: `repro/grpc-793/harness/{buggy,fixed}/main.go`, the extracted model already measured in the Go 1.22 image
- this is the same workload as the application job's model runs, now in the same image as the complete application

| variant | mode | trial | exit | oracle printed | deadlock reported |
|---|---|---|---|---|---|
| buggy | symptom | 1 | 124 | no | no |
| buggy | symptom | 2 | 124 | no | no |
| buggy | symptom | 3 | 124 | no | no |
| fixed | symptom | 1 | 0 | yes | no |
| fixed | symptom | 2 | 0 | yes | no |
| fixed | symptom | 3 | 0 | yes | no |
| buggy | detector | 1 | 124 | no | no |
| buggy | detector | 2 | 124 | no | no |
| buggy | detector | 3 | 124 | no | no |

Counts:

- buggy symptom trials with the oracle: 0/3
- buggy symptom trials reporting a deadlock: 0/3
- detector mode trials reporting a deadlock: 0/3
- fixed control trials completing: 3/3
