# D's speaking script - pages 0, 1, 2 and 9

Speaker: Guo Zijia (1240015875), role D (analysis, report & presentation).
Deck: ten pages. D owns 0, 1, 2 and 9; A owns 3 and 4, C owns 5, 6 and 8,
B owns 7.

D's speaking time is **45 seconds for the opening block** (0:00-0:45) plus
**15 seconds for the closing** (4:45-5:00) - 60 seconds in total. The
opening block finishes 15 seconds early so page 3 can start on the minute;
that slack is deliberate, not a gap.

Every number spoken below points at a file in the repository; the source is
repeated in each slide's footer.

Files: `slides/S0-D.pptx`, `slides/S1-D.pptx`, `slides/S2-D.pptx`,
`slides/S9-D.pptx` (built by `slides/build_d_pages.py`, which fails the
build if any text would overflow its box).

---

## S0 - Title (8 s, 0:00-0:08)

> Good morning. We are Group 5.
> We replicated Tu et al.'s ASPLOS 2019 study of Go concurrency bugs.
> Our question: does the paper survive a rerun?

**Sources:** `report/main.tex` · `docs/team_division.md` · `docs/claims.md`

**Q&A detail.** Paper: Tu, Liu, Song, Zhang, *Understanding Real-World
Concurrency Bugs in Go*, ASPLOS 2019. Our split: A owns the data pipeline and
the statistics, B the build and run environment, C the bug reproductions and
the detector runs, D the claims file, the report and this presentation.

---

## S1 - The problem (20 s, 0:08-0:28)

> The paper collected 171 bugs from six production Go programs.
> The surprise: message passing, not shared memory, causes 49 of the 85 blocking bugs.
> And Go's own detectors miss most - deadlock 2 of 21, race 10 of 20.

**Sources:** `scripts/parse_dataset.py` (PAPER[5], PAPER[6]) · `docs/claims.md`,
Claim 1 and Claim 3 · Tu et al., ASPLOS 2019, Tables 5, 6, 8, 12 ·
<https://songlh.github.io/paper/go-study.pdf>

**Q&A detail.**
- 171 = 85 blocking + 86 non-blocking, the paper's Table 5 total row.
- The 49 comes from paper Table 6 by adding the three message-passing cause
  columns: Chan 29 + ChanWith 16 + MessagingLib 4 = 49 of the 85 cause
  assignments; the other 36 are Mutex 28 + RWMutex 5 + Wait 3.
- The detector figures are **the paper's**, not ours: the deadlock detector
  fires on 2 of 21 reproduced blocking bugs (Table 8), the race detector on
  10 of 20 reproduced non-blocking bugs (Table 12). We quote them as the
  paper's because our own coverage is not measured yet - C's pages 5 and 6
  show exactly how far our measurements reach.
- 94 of 169 is our count of records carrying a non-traditional label
  (`docs/claims.md`, Claim 2). Our level-1 recomputation of these cells is
  A's page 4.

---

## S2 - Three layers (17 s, 0:28-0:45)

> We split the replication into three layers.
> L1 recomputes the paper's tables; L2 rebuilds the bugs and re-runs the detectors; the extension measures the loop-variable change on one workload.
> Every level-2 number says extracted_model or original_application.

**Sources:** `report/main.tex` §1.3 (scope) · `docs/claims.md` ·
`docs/environment.md` · `repro/week2-results.md` · `repro/week3-results.md`

**Q&A detail.**
- Level one: 169 commit-backed records, 83 blocking and 86 non-blocking,
  written to `results/tables/*.csv` by `scripts/parse_dataset.py`.
- Level two: three extracted models, plus one application-level bug
  (grpc-793) built from the real upstream grpc-go tree - C's pages 5 and 6.
- Extension: measured on one extracted workload. Under `go 1.21` semantics the
  loop-capture symptom appears in 3 of 3 trials; under `go 1.22` it is absent
  in 3 of 3. We state it as a mechanism result on one workload, not as a claim
  about the paper's eleven real programs.
- The extracted_model / original_application label is not bookkeeping: the
  paper's Table 8 coverage is an application-level measurement, so a number
  from an extracted model cannot be compared with it.

---

## S9 - Conclusion (15 s, 4:45-5:00)

> Verdict: partially reproduced.
> The taxonomy and the fix-strategy counts reproduce exactly; every difference has a named cause.
> Our detector coverage is unmeasured, so claim three stays inconclusive.

**Sources:** `report/main.tex`, conclusion · `docs/claims.md` (Claim 1,
Claim 2, Claim 3) · `docs/weekly-log.md`

**Q&A detail.**
- **Claim 1 supported:** under the paper's own assignment convention every
  cell of Tables 5, 6 and 7 matches - see A's page 4.
- **Claim 2 supported for the counts:** 94 of 169 records (55.6 %) carry a
  non-traditional label, and Tables 9 and 10 match in every cell. We
  deliberately do not extend the paper's claim beyond this dataset.
- **Claim 3:** the paper's 2 of 21 deadlock and 10 of 20 race findings are the
  paper's; our own comparable coverage is unmeasured, so we report the
  negative result rather than an estimate.
- **Overall: partially reproduced.** If asked why not simply "reproduced":
  because our comparable coverage over complete applications is still
  unmeasured, and we would rather report that gap than fill it with an
  estimate. The extension is measured, but only at the scale of one
  extracted workload.

---

## Numbers to keep at hand

`171` · `85 / 86` · `49 of 85` · `2 of 21` · `10 of 20` · `94 / 169 =
55.6 %` · `169` · `83 / 86` · `105 / 65`

Extension (ours, one workload): `3 / 3` capture under `go 1.21`, `0 / 3`
under `go 1.22`.

## Hard rules for these four pages

- The 171, the 49, the 2 of 21 and the 10 of 20 are **the paper's** numbers.
  Say "the paper" when quoting them.
- 94 of 169 is **our** number (Claim 2); 105 and 65 are ours (Table 5).
- Never quote a coverage figure of our own: our comparable detector coverage
  over complete applications is unmeasured.
- If a question asks about the extension, the answer is the measured one:
  3 of 3 trials capture under `go 1.21`, 0 of 3 under `go 1.22`, on one
  extracted workload. Say plainly that it does not extend to the paper's
  eleven real programs.
