# C1/C2 report handoff, 2026-12-06

Owner: Haotong Xie (1230022122), GitHub StrongmanWhite.

## Completed deliverables

- CI: `.github/workflows/repro.yml`, job `grpc-793-model-legacy`.
- Runner and replay protocol: `repro/grpc-793/legacy_compare.py` and
  `repro/grpc-793/LEGACY-COMPARISON.md`.
- Measurement: `results/ci/model-legacy-20261206T1400Z.md`.
- Original evidence: `repro/grpc-793/app/evidence/2026-12-06-model-linux/`.
- Three-group comparison: `repro/week3-results.md` (Windows model / Linux
  model / Linux application, with historical sample sizes preserved).
- Claim 3 evidence updated in `docs/claims.md`; overall verdict unchanged.
- Submission: [PR #3](https://github.com/Henry0630/CS340-Replication/pull/3).

## Replacement paragraph for D's report

On December 6, we ran the grpc-793 extracted model and complete application in
the same Linux Go 1.12.17 container, with CGO enabled, GOMAXPROCS=4 and a
10-second watchdog. For each workload, all three buggy trials timed out with
mutex-wait stacks, while all three fixed controls completed. Three separate
deadlock-detector trials produced no automatic report; three race-instrumented
trials also produced no data-race report. Thus the model and application agree
under this controlled environment. The historical Windows model reported a
deadlock in its single detector trial, but OS and CGO change together across
Windows and Linux, preventing attribution to either factor. These repeated
measurements of one bug do not estimate the paper's detector coverage.

Source: [CI run 47658212497](https://github.com/Henry0630/CS340-Replication/actions/runs/47658212497).
All six jobs passed; all 22 offline tests passed. The evidence archive contains
24 trial records. The ZIP digest and 91 original files were checked against
GitHub and the CI manifest, respectively.

## Report locations to reconcile

- L2 application results paragraph: retain November 29 as historical, then
  add the new three-trial application **and** model comparison.
- Claim 3 verdict table: use the new detector counts while retaining
  "inconclusive for us" for the paper's coverage claim.
- Detector protocol/deviations: distinguish the week-two one-trial protocol
  from the December 6 three-trial supplement. The 100-run race protocol was
  not performed.
- Remove current-tense claims that the Linux Go 1.12 model comparison is
  unmeasured. Do not relabel the old Windows detector observation as three trials.
- Preserve the distinction between a watchdog timeout, an automatic deadlock
  report, and a data-race report. The new child exit 2 follows SIGQUIT; it is
  not evidence of an automatic deadlock report.
- Credit B's separate measured loop-capture extension. It uses one Go 1.22.4
  toolchain and two module language directives, not two compiler versions.

The report and assembled slide deck are left for D's coordinated final build.
B's independent review precedes merging; no main-branch merge or final tag is
performed by this submission.
