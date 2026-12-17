One row per commit that matters. This file is the evidence behind the
contribution statement in the report: the assistant/TA reads `git log` and
this table together, so every line here must correspond to a real commit.

| Week | Date | Member | Commit summary | Report section it feeds |
|---|---|---|---|---|
| 1 | 2026-11-08 | 辛相天 (A) | `dataset: add tables check and deviations draft` | Deviations |
| 1 | 2026-11-08 | 张歆海 (B) | `env: pin experiment image with build-time race smoke test` | Reproduction Setup |
| 1 | 2026-11-08 | 张歆海 (B) | `env: add environment report script and hand-off checklist` | Reproduction Setup |
| 1 | 2026-11-08 | 张歆海 (B) | `docs: add markdown-to-html converter for shareable documents` | — |
| 1 | 2026-11-08 | 张歆海 (B) | `meta: record role B in team table` | Team division |
| 1 | 2026-11-08 | 张歆海 (B) | `meta: force LF line endings for scripts and Dockerfile` | — |
| 1 | 2026-11-08 | 谢昊桐 (C) | `data: add pinned dataset pipeline and verified tables` | Reproduction Setup, Results |
| 1 | 2026-11-08 | 谢昊桐 (C) | `repro: complete week-one candidate selection and protocol` | Reproduction Setup, L2 scope |
| 1 | 2026-11-08 | 郭子嘉 (D) | `meta: fill role table with member names` | Team division |
| 1 | 2026-11-08 | 郭子嘉 (D) | `report: add introduction draft and weekly log` | Introduction |
| 2 | 2026-11-14 | 张歆海 (B) | `env: add verify.sh to capture measured L2 environment` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: build the experiment image on a clean CI runner` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: run verify.sh with bash and assert measured output in CI` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `ci: publish measured environment back into the repository` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: rename smoke program so go build sees a package` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: pull base image explicitly so its digest can be pinned` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: pin base images by digest and record the measured L2 environment` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: point environment.md at the digest-pinned measurement run` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `env: ignore the raw verify.sh output at repo root` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `docs: add week 2 task assignment and local measurement route` | — |
| 2 | 2026-11-14 | 张歆海 (B) | `env: note the optional local Docker route in the decision log` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `docs: collaborator invite belongs to the repo owner, not role D` | — |
| 2 | 2026-11-14 | 张歆海 (B) | `env: record that the local Docker attempt was abandoned` | Reproduction Setup |
| 2 | 2026-11-14 | 张歆海 (B) | `docs: collaborator access was set up in week 1` | — |
| 2 | 2026-11-15 | 郭子嘉 (D) | `docs: record the final weekly-log alignment commit` | Contribution Statement |
| 2 | 2026-11-14 | 郭子嘉 (D) | `docs: reconcile claims with review and record deviations` | Claims, Deviations |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: fill setup, results, discrepancy and extension sections` | Reproduction Setup, Results, Analysis of Discrepancies, Extension |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: reduce claims to three with verdicts and add figures` | Claims, Results, Analysis of Discrepancies |
| 2 | 2026-11-14 | 郭子嘉 (D) | `meta: document starting code, workloads and build commands` | Reproduction Setup |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: make paper-vs-ours comparison legible in figures` | Results |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: number and cross-reference the remaining tables` | Reproduction Setup, Analysis of Discrepancies |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: drop textcomp dependency that broke compilation` | Analysis of Discrepancies |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: correct cover-page reference to a file the repo does not contain` | Reproduction Setup |
| 2 | 2026-11-14 | 郭子嘉 (D) | `docs: move the deviation register to a filename the role table leaves free` | Deviations |
| 2 | 2026-11-14 | 郭子嘉 (D) | `report: make the report compile and keep every table inside the text width` | Reproduction Setup, Analysis of Discrepancies |
| 2 | 2026-11-15 | 郭子嘉 (D) | `report: replace the pending environment rows with the measured values` | Reproduction Setup, Claims |
| 2 | 2026-11-15 | 郭子嘉 (D) | `meta: merge B's measured experiment environment into main` | Reproduction Setup |
| 2 | 2026-11-15 | 郭子嘉 (D) | `report: fix the remaining LaTeX errors so the PDF builds cleanly` | Reproduction Setup, Analysis of Discrepancies |
| 2 | 2026-11-15 | 郭子嘉 (D) | `docs: point the role table at the real deviations file and log the merge` | Team division |
| 2 | 2026-11-15 | 郭子嘉 (D) | `docs: align the weekly log with the commit subjects` | Contribution Statement |
| 2 | 2026-11-14 | Henry0630 (repo owner) | `Update team members in README.md` | Team division |
| 2 | 2026-11-14 | Henry0630 (repo owner) | `Update 郭子嘉's ID in README.md` | Team division |
| 2 | 2026-11-15 | 辛相天 (A) | `dataset: verify all recomputed tables cell by cell` — verified each recomputed table against the paper | Tables, Deviations |
| 2 | 2026-11-15 | 辛相天 (A) | `Add files via upload` — added the deviations table and the BoltDB gap analysis | Deviations |
| 2 | 2026-11-15 | 谢昊桐 (C) | `docs: record measured week-two repro results and limits` | Deliverables |
| 2 | 2026-11-15 | 谢昊桐 (C) | `docs: record week-two reproducer status and C1-C4 wording` | Deliverables |
| 2 | 2026-11-15 | 谢昊桐 (C) | `meta: keep CI environment measurement on c-repro` | — |
| 2 | 2026-11-15 | 谢昊桐 (C) | `meta: sync week-two requirements from main` | — |
| 2 | 2026-11-15 | 谢昊桐 (C) | `repro: add 3 working reproducers for blocking bugs` | Results (§3.5) |
| 2 | 2026-11-15 | 谢昊桐 (C) | `repro: align runners with week-two exit and log contract` | Reproduction Setup |
| 2 | 2026-11-15 | 谢昊桐 (C) | `repro: run three models in pinned Docker image` | Results (§3.5) |
| 2 | 2026-11-15 | 郭子嘉 (D) | `docs: list every week-two commit in the weekly log` | Contribution Statement |
| 3 | 2026-11-22 | 辛相天 (A) | `dataset: verify all recomputed tables cell by cell and add extracted model note` | Tables, Deviations |
| 3 | 2026-11-21 | 张歆海 (B) | `docs: keep list numbering when items are hard-wrapped` | Deliverables |
| 3 | 2026-11-21 | 张歆海 (B) | `env: add a pinned legacy toolchain for pre-modules upstream revisions` | Reproduction Setup |
| 3 | 2026-11-21 | 张歆海 (B) | `env: fix the clone URL for host-qualified import paths` | Reproduction Setup |
| 3 | 2026-11-21 | 张歆海 (B) | `env: publish the week-three environment measurement for the legacy toolchain` | Reproduction Setup |
| 3 | 2026-11-21 | 郭子嘉 (D) | `docs: add the week-three plan and update the weekly log` | Contribution Statement |
| 3 | 2026-11-21 | 郭子嘉 (D) | `meta: merge A cell-by-cell verification into main` | — |
| 3 | 2026-11-21 | 郭子嘉 (D) | `meta: normalise line endings of the merged deviation notes` | — |
| 3 | 2026-11-21 | 郭子嘉 (D) | `meta: wire the dataset regression suite into make test` | — |
| 3 | 2026-11-21 | 郭子嘉 (D) | `report: add the evidence-by-layer table to the results` | Results (§3.1) |
| 3 | 2026-11-21 | 郭子嘉 (D) | `report: fold the measured week-two reproducer results into the report` | Results (§3.5) |
| 3 | 2026-11-21 | 郭子嘉 (D) | `report: record the pinned legacy toolchain in the environment table` | Setup (§2.3) |
| 3 | 2026-11-22 | 谢昊桐 (C) | `docs: compare application-level and extracted-model detector outcomes` | Deliverables |
| 3 | 2026-11-22 | 谢昊桐 (C) | `meta: sync week-three requirements from main` | — |
| 3 | 2026-11-22 | 谢昊桐 (C) | `repro: improve week-three evidence and reporting` | Reproduction Setup |
| 3 | 2026-11-22 | 谢昊桐 (C) | `repro: run the full application build for one blocking bug` | Results (§3.5) |
| 3 | 2026-11-22 | 辛相天 (A) | `docs: update weekly log for week 3` | Contribution Statement |
| 4 | 2026-11-27 | 张歆海 (B) | `slides: add S7 critical-analysis page and speaker notes` | Presentation |
| 4 | 2026-11-29 | 张歆海 (B) | `slides: add the S7 page as a copyable pptx` | Presentation |
| 4 | 2026-11-29 | 郭子嘉 (D) | `slides: add the assembled deck and week-four weekly log` | Presentation |
| 4 | 2026-11-29 | 辛相天 (A) | `Add files via upload` — added report/figures/*.png and the extension data | Tables, Figures, Traceability |
| 4 | 2026-11-29 | 辛相天 (A) | `Add files via upload` — added slides/S3-A.pptx and slides/S4-A.pptx | Presentation |
| 4 | 2026-11-29 | 辛相天 (A) | `Add files via upload` — added results/tables/*.csv, the recomputed table data | Tables |
| 4 | 2026-11-29 | 辛相天 (A) | `Add tables_check.md for cell-by-cell verification` — added docs/tables_check.md | Tables |
| 4 | 2026-11-29 | 辛相天 (A) | `Add documentation for deviations from paper setup` — added docs/deviations.md | Deviations |
| 4 | 2026-11-29 | 辛相天 (A) | `Create traceability.md` — added docs/traceability.md | Traceability |
| 4 | 2026-11-29 | 谢昊桐 (C) | `docs: confirm the final-week contributor account` | Deliverables |
| 4 | 2026-11-29 | 谢昊桐 (C) | `meta: sync final-week team changes` | — |
| 4 | 2026-11-29 | 谢昊桐 (C) | `repro: preserve container arguments and publish final-week evidence` | Reproduction Setup |
| 4 | 2026-11-29 | 谢昊桐 (C) | `repro: publish measured Linux application results and environment` | Results (§3.5) |
| 4 | 2026-11-29 | 辛相天 (A) | `docs: add week 4 log for A` | Deliverables |
| 4 | 2026-11-29 | 辛相天 (A) | `docs: update weekly log for slides submission` | Contribution Statement |
| 4 | 2026-11-29 | 郭子嘉 (D) | `meta: merge C's week-three reproduction work` | — |
| 4 | 2026-11-29 | 郭子嘉 (D) | `meta: merge D slide pages and speaking script into main` | — |

**Week 4 (11/23 - 11/29).** The rows above are the commits that exist in this window:
B's two ``slides:`` commits and the deck this row belongs to. **A and C had not pushed
anything into this window when the deck was assembled (2026-11-29 15:00)**, so there are no rows for
them yet - and both are still needed: every member needs at least one commit carrying their student
id and full name before Sunday 23:59, and a missed week cannot be recovered.
| 5 | 2026-11-30 | 郭子嘉 (D) | `slides: rebuild D pages with real Arial metrics and add the preview renderer` | Presentation |
| 5 | 2026-11-30 | 郭子嘉 (D) | `slides: assemble the ten-page deck from the member pages and export the PDF backup` | Presentation |
| 5 | 2026-11-30 | 郭子嘉 (D) | `meta: merge the assembled ten-page deck and the D page rebuild into main` | — |
| 5 | 2026-11-30 | 郭子嘉 (D) | `Merge remote-tracking branch 'origin/main'` | — |
| 5 | 2026-11-30 | 郭子嘉 (D) | `slides: rebuild the deck from the repository member pages and refresh the PDF` | Presentation |
| 5 | 2026-12-06 | 张歆海 (B) | `docs: record the final delivery manifest and S7 handout` | Deliverables |
| 5 | 2026-12-06 | 张歆海 (B) | `report: align the L2 section and dates with the final measurements` | Results (§3.5) |
| 5 | 2026-12-06 | 张歆海 (B) | `report: state the complete-application result in the verdicts, limitations and AI statement` | Results (§3.5), Analysis (§4.1) |
| 5 | 2026-12-06 | 张歆海 (B) | `report: bring the claim verdict and the L2 opener in line with the complete-application run` | Analysis (§4.1) |
| 5 | 2026-12-06 | 张歆海 (B) | `report: remove the last statements that the level-2 runs were not executed` | Results (§3.3) |
| 5 | 2026-12-06 | 郭子嘉 (D) | `meta: merge A branch into main - his cell-by-cell verification restored` | — |
| 5 | 2026-12-06 | 郭子嘉 (D) | `slides: derive the repository path from the script location` | Presentation |
| 5 | 2026-12-06 | 张歆海 (B) | `ext: add the loop-capture workload and its two-arm CI job` | Extension (§5) |
| 5 | 2026-12-06 | 张歆海 (B) | `ext: make the results commit robust in CI` | Extension (§5) |
| 5 | 2026-12-06 | 张歆海 (B) | `ext: run the extension on setup-go instead of a container so CI can publish results` | Extension (§5) |
| 5 | 2026-12-06 | 张歆海 (B) | `report: publish the extension result and its single-factor design` | Extension (§5) |
| 5 | 2026-12-06 | 张歆海 (B) | `docs: record the measured extension in the delivery manifest` | Deliverables |
| 5 | 2026-12-06 | 张歆海 (B) | `report: repair the evidence-by-layer table, whose cells were terminated as rows` | Setup (§2.1) |
| 5 | 2026-12-06 | 张歆海 (B) | `report: repair the environment table rows and describe the extension toolchain correctly` | Setup (§2.3) |
| 5 | 2026-12-06 | 辛相天 (A) | `tables: add a scripted check against the published tables` | Tables |
| 5 | 2026-12-06 | 辛相天 (A) | `env: add check-tables to Makefile` | Build |
| 5 | 2026-12-06 | 辛相天 (A) | `Update weekly-log.md` — recorded the week-five commits in this log | Contribution Statement |
| 5 | 2026-12-06 | 张歆海 (B) | `docs: add the week-five rows to the contribution log` | Contribution Statement |
| 5 | 2026-12-06 | 张歆海 (B) | `docs: record the five-configuration detector finding in the manifest` | Deliverables |
| 5 | 2026-12-06 | 张歆海 (B) | `report: add the same-image model measurement and the environment table` | Setup (§2.3) |
| 5 | 2026-12-06 | 张歆海 (B) | `report: cite the published artifact and run id for the same-image measurement` | Report |
| 5 | 2026-12-06 | 张歆海 (B) | `report: give the environment table fixed columns so its long paths cannot overflow` | Setup (§2.3) |
| 5 | 2026-12-06 | 张歆海 (B) | `repro: drop the duplicate model-legacy results from the repeated runs` | Results (§3.5) |
| 5 | 2026-12-06 | 张歆海 (B) | `repro: keep one model-legacy result file and stop re-running on documentation only` | Results (§3.5) |
| 5 | 2026-12-06 | 张歆海 (B) | `repro: measure the extracted model in the legacy Linux image, closing the OS/CGO confound` | Results (§3.5) |
| 5 | 2026-12-06 | 张歆海 (B) | `repro: retry the results push so the model-legacy file always lands` | Results (§3.5) |
| 5 | 2026-12-06 | 辛相天 (A) | `docs: record A's week 5 commits in weekly log` | Contribution Statement |
| 5 | 2026-12-06 | 谢昊桐 (C) | `repro: add same-image legacy comparison and three-trial detectors` | Results (§3.5) |
| 5 | 2026-12-06 | 谢昊桐 (C) | `repro: preserve exact supplemental evidence bytes on Windows` | Reproduction Setup |
| 5 | 2026-12-06 | 谢昊桐 (C) | `repro: publish verified C1 C2 measurements and comparison` | Results (§3.5) |
| 6 | 2026-12-14 | 郭子嘉 (D) | `docs: reconcile the extension status with the measured result and check Table 7 against the paper` | Results (§3.5), Extension (§5) |
| 6 | 2026-12-14 | 郭子嘉 (D) | `report: add the Misc total to the Table 7 gap table` | Analysis of Discrepancies (§4.3) |
| 6 | 2026-12-14 | 郭子嘉 (D) | `slides: state the measured extension result on pages 2 and 9 and rebuild the deck` | Extension (§5) |
| 6 | 2026-12-14 | 郭子嘉 (D) | `docs: make every weekly-log row point at a real commit and add the missing 42 rows` | Contribution Statement |
| 6 | 2026-12-15 | 郭子嘉 (D) | `report: keep every table beside the text that cites it, number the captions in English and remove the overfull boxes` | Writing Quality (all tables and figures) |
| 6 | 2026-12-15 | 郭子嘉 (D) | `docs: align the delivery manifest with the report's three claims and the BoltDB scope` | Final delivery manifest |
| 6 | 2026-12-15 | 郭子嘉 (D) | `meta: ignore the rendered slide previews` | — |
| 6 | 2026-12-15 | 郭子嘉 (D) | `report: number the bibliography heading in English` | Writing Quality (references) |
| 6 | 2026-12-15 | 郭子嘉 (D) | `slides: track C's member page file so the deck can be rebuilt from a clean clone` | Reproducibility (slides) |
| 6 | 2026-12-15 | 郭子嘉 (D) | `report: rewrite the prose in the plain English of the reviewed draft` | All sections |
| 6 | 2026-12-15 | 郭子嘉 (D) | `report: write the report prose in our own words instead of porting the reference draft` | All sections |
| 6 | 2026-12-15 | 郭子嘉 (D) | `docs: add the week 6 rows to the contribution log` | Contribution Statement |
| 6 | 2026-12-15 | 郭子嘉 (D) | `docs: record the bibliography heading fix in the contribution log` | Contribution Statement |
| 6 | 2026-12-15 | 郭子嘉 (D) | `docs: record the independently written report in the contribution log and fix the week-6 author cell` | Contribution Statement |
| 6 | 2026-12-15 | 郭子嘉 (D) | `docs: record the prose rewrite in the contribution log` | Contribution Statement |
| 6 | 2026-12-15 | 郭子嘉 (D) | `docs: record the slide source commit in the contribution log` | Contribution Statement |
C's pending work is listed in the group checklist; each member still needs a commit that carries their student id before the final deadline.

### Completeness note




This table lists every commit in the repository that carries a student id
and a `docs`/`report`/`meta`/`data`/`env`/`repro` scope, plus the
repository owner's README updates, plus the commits that 辛相天 (A) made
through the GitHub web interface. Those web-interface commits carry
subjects that GitHub generated, so each of those rows quotes the subject
as it appears in `git log` and names the files the commit added.
Commits that only created or removed a placeholder file are not listed. The automated
`ci: publish measured environment ...` commits made by
`github-actions[bot]` are not listed individually; they republish the
measured environment block that B's `env:` commits produce.




One commit is necessarily absent from this table: the commit that
appends this note. A row cannot describe its own commit, so the last
row always refers to the commit before it.


