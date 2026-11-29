# Role C contribution record

Member: Haotong Xie. Student ID: 1230022122. GitHub: StrongmanWhite.

Account confirmed for the final-week submission on 2026-11-29. GitHub resolves
the existing student-email commits to StrongmanWhite even where their Git
author display name is Nobody325sun. Preserve the published commit history;
new commits use the confirmed account name.

This note is evidence for D's canonical weekly log and contribution statement.
It records completed work and remaining experiment scope without changing
other members' histories or claiming their work.

| Work | Evidence | Report use |
|---|---|---|
| Implement the missing pinned-data fetcher and offline parser; add regression tests, original workbook, five computed tables, and a 169-record inventory | [Commit 1b3e968](https://github.com/Henry0630/CS340-Replication/commit/1b3e9684120b4253aeb1336747ff20417cff4b7e) | Setup, Workloads, Results |
| Select ten candidates across three repositories; inspect fixing commits and the pre-fix source; define triggers, controls, risk, and effort | [Candidate document](candidates.md), introduced with this note | Workloads, Reproduction Setup |
| Define the reproducibility interface and separate trigger evidence from detector reports | [Reproducer specification](../repro/README.md), introduced with this note | Setup, Methodology |
| Review C1-C4 against actual data and the paper; distinguish additional team checks from paper protocol | [Claims review](claims-review.md), introduced with this note | Claims, Deviations, Limitations |

The data-pipeline work is a cross-role prerequisite implemented at the user's
request, even though the original role table assigned the pipeline to A.
It does not transfer ownership of A's subsequent statistical analysis to C.

## Week-one validation performed

- The 12 existing data-pipeline tests pass; the workbook hash is verified.
- Candidate IDs, commit hashes, source rows, patch-size limits, and reproduction
  flags are checked against the committed CSV.
- Fixing commits and first parents were retrieved from upstream GitHub; the
  relevant pre-fix source files were read for all ten candidates.
- The new documents use English text and resolve their local links.
- No Go/Docker build, real bug reproduction, or detector run is claimed.

## Final-week work (2026-11-23 to 2026-11-29)

- Update [the application results report](../repro/week3-results.md) with the
  four requested items: target, attempted steps, reproducible next step, and
  extension status. Preserve November 22 as the local measurement date.
- Publish [59 original text evidence files and their SHA-256 manifest](../repro/grpc-793/app/evidence/2026-11-22-windows/README.md),
  making the existing Windows results reviewable without access to this machine.
- Diagnose and fix lost CLI arguments when the application runner re-enters
  Docker. The regression test first failed for buggy, fixed, and detector
  invocations, and checks an output path containing spaces as well.
- Add the offline regression suite to the reproducer workflow. All five jobs
  passed in [run 46227420222](https://github.com/Henry0630/CS340-Replication/actions/runs/46227420222).
  Publish its 30 original Linux application evidence files: buggy 3/3 timeouts
  with mutex-blocked stacks, fixed 3/3 completions, detector trial not detected.
  Mock launcher tests and measured Go experiments are reported separately.
- Local validation: all 14 unit tests pass; the table pipeline reproduces its
  existing documented differences; all 59 archived files match their originals
  and manifest hashes; all 7 application JSONL rows agree with the raw outputs.
- Extension: **protocol defined, runs pending** for both Go 1.21.13 and 1.22.4.
  Published environment smoke tests are not loop-capture experiments. Claim 3
  remains inconclusive for application-level detector coverage.

## AI assistance

Codex assisted with the data scripts, tests, source inspection, candidate
selection, experiment specification, and document drafting under the member's
direction. In the final week it also assisted with evidence archival, launcher
diagnosis and repair, regression checks, and the status update. This disclosure
should be incorporated into the final report's AI
usage statement. AI assistance is not evidence that an experiment was executed.

## Remaining team workflow

D owns `docs/weekly-log.md` and the canonical claims text on `d-report`.
Reconcile their descriptions with these actual contributions and commit
subjects during review. B reviews C according to the review rotation. A PR
and the required reviewer decision precede merging into main. The final-week
submission is on `c-repro` and existing PR #2. The Linux application result is
now backed by real workflow output. D should use the updated C results table
when reconciling the report, slides, and canonical weekly log. B's independent
review remains required before merging.
