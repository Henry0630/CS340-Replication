# Final delivery manifest

Repository: <https://github.com/Henry0630/CS340-Replication>
Target paper: Tu, Liu, Song, Zhang. *Understanding Real-World Concurrency Bugs in Go.* ASPLOS'19.
Final tag: **`v1.0`** (check with `git ls-remote --tags origin`).

## What to hand in

| Item | File in this repository | Notes |
|---|---|---|
| Report (PDF) | `report/main.pdf` | Compiled by CI from `report/main.tex` (XeLaTeX + ctex); build log in `results/ci/report-build.md` |
| Slides (PDF backup) | `slides/final.pdf` | 10 pages, page numbers on every page; source per-member pages under `slides/` |
| Slides (editable) | `slides/final.pptx` | Assembled deck |
| Reproducibility evidence | `results/ci/`, `results/tables/` | Raw measurement blocks and recomputed tables |
| L2 evidence | `repro/*/runs.jsonl`, `repro/week2-results.md`, `repro/week3-results.md` | Per-run verdicts, stdout/stderr, stacks |
| Contribution record | `docs/weekly-log.md` | Commit → report section mapping |

## How to rebuild everything

```bash
# Level 1 — tables (no toolchain needed, < 2 s)
python scripts/fetch_dataset.py --check      # dataset pinned by commit + sha256
python scripts/parse_dataset.py              # writes results/tables/*.csv, prints paper-vs-ours

# Environment + measurement (needs Linux containers; CI does this on every push)
bash docker/verify.sh                        # builds go1.22 + go1.21 images, measures, checks -race
docker build -f docker/legacy/Dockerfile -t cs340-legacy:go1.12 .   # pre-modules toolchain

# Report
cd report && latexmk -xelatex main.tex       # what the CI job does
```

CI: `.github/workflows/env.yml` (environment + legacy toolchain), `report.yml` (report build), `repro.yml` (L2 reproducers).

## Verdicts

| Claim | Verdict |
|---|---|
| C1 taxonomy / message passing dominates blocking bugs | supported, with four cells explained by two data facts |
| C2 released dataset is representative | partially — 83 blocking patches shipped vs 85 published |
| C3 non-blocking bugs dominated by shared memory | supported (Tables 9 and 10 reproduce cell-by-cell) |
| C4 built-in detectors miss most bugs | supported in the paper, **inconclusive for us** — five configurations; the same model reports the deadlock under Go 1.12 Windows/CGO-off and stays silent under Go 1.12 Linux/CGO-on, so the verdict tracks the environment, not the toolchain |

Extension (Go 1.21 vs 1.22 loop-variable semantics): **measured** — the same
workload on one toolchain, differing only in the module's `go` directive,
captures the loop variable under `go 1.21` in 3/3 trials and does not under
`go 1.22` in 3/3. Raw table: `results/ext/loopcapture-*.md`; job:
`.github/workflows/ext.yml`.

## Known limitations (stated in the report)

1. L2 scale: one complete application plus three extracted models cannot estimate the paper's coverage (Table 8: 2/21; Table 12: 10/20 remain the paper's numbers).
2. The Windows-versus-Linux detector difference changes OS and `CGO_ENABLED` at once, so it is not attributed to a single factor.
3. Two BoltDB blocking bugs are absent from the released dataset and could not be bound to commits.

## Team

| Role | Member | Scope |
|---|---|---|
| A | 辛相天 1240006592 | dataset pipeline, Tables 5/6/7/9/10, figures |
| B | 张歆海 1240012291 | images and digests, legacy toolchain, CI evidence, S7 page |
| C | 谢昊桐 1230022122 | reproducers, detector experiments, L2 results |
| D | 郭子嘉 1240015875 | claims, report, deck, merges, weekly log |
