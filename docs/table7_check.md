# Table 7 — cell-by-cell check against the paper

Claim 2's evidence for the paper's *fix-strategy* table could previously only
be traced back to our own CSV: `results/tables/table7.csv` is computed from
the released workbook, and the paper's column was a transcription inside
`scripts/parse_dataset.py`. Nothing tied that transcription back to the
paper's own printed table.

The paper is publicly reachable
(<https://songlh.github.io/paper/go-study.pdf>, ASPLOS'19, §5.2,
"Table 7. Fix strategies for blocking bugs"), so the transcription has now
been checked against the printed table directly. This document records that
check, cell by cell.

Owner: D (analysis). The check was possible once the paper PDF was
reachable from the build machine; the earlier blocker was a network failure
fetching it, not a missing source.

## The paper's table as printed

Paper Table 7, §5.2, with its own row grouping (Shared Memory / Message
Passing) and its column headings *Adds, Moves, Changes, Removes, Misc.*:

| Cause | Adds | Moves | Changes | Removes | Misc. |
|---|---:|---:|---:|---:|---:|
| Mutex | 9 | 7 | 2 | 8 | 2 |
| Wait | 0 | 1 | 0 | 1 | 1 |
| RWMutex | 0 | 2 | 0 | 3 | 0 |
| Chan | 15 | 1 | 5 | 4 | 4 |
| Chan w/ | 6 | 3 | 2 | 4 | 1 |
| Messaging Lib | 1 | 0 | 0 | 1 | 2 |
| **Total** | **31** | **14** | **9** | **21** | **10** |

Read from the PDF text layer of Table 7, which is on **page 8** of the PDF:
the table body is in the left column with its caption, *Table 7. Fix
strategies for blocking bugs.*, directly beneath it. Two neighbouring
tables are easy to confuse with it, so both are noted here. The right
column of the same page carries **Table 8**, the deadlock detector
(*Mutex 7 / Chan 8 / Chan w/ 4 / Messaging Libraries 2*, total 21 used and
2 detected). The fix-strategy table for **non-blocking** bugs is **Table
10** on page 11, and its column header also begins *Adds, Moves* — a
search for that header alone finds the wrong table.

## The transcription used by the parser

`scripts/parse_dataset.py` carries the paper's values as `PAPER[7]`:

~~~python
7: [[9, 7, 2, 8, 2], [0, 1, 0, 1, 1], [0, 2, 0, 3, 0],
    [15, 1, 5, 4, 4], [6, 3, 2, 4, 1], [1, 0, 0, 1, 2]],
~~~

Compared with the printed table above, row by row and cell by cell:
**all 30 body cells and all 5 total cells agree**. The transcription is
faithful, and the row order (Mutex, Wait, RWMutex, Chan, Chan w/,
Messaging Lib) and the column order (Adds, Moves, Changes, Removes, Misc.)
are the paper's.

## Our recomputation against the paper, cell by cell

`results/tables/table7.csv` is computed from the released workbook by
`make tables`; the comparison below is that file against the paper column
above. "raw labels retained" means the workbook's original cause label is
kept, so a record that carries two causes appears in both cause rows.

| Cause / strategy | paper | ours | delta | cause of the delta |
|---|---:|---:|---:|---|
| Mutex / Adds | 9 | 9 | 0 | — |
| Mutex / Moves | 7 | 7 | 0 | — |
| Mutex / Changes | 2 | 2 | 0 | — |
| Mutex / Removes | 8 | 8 | 0 | — |
| Mutex / Misc | **2** | **1** | **−1** | excluded `boltdb#392` |
| Wait / Adds | 0 | 0 | 0 | — |
| Wait / Moves | 1 | 1 | 0 | — |
| Wait / Changes | 0 | 0 | 0 | — |
| Wait / Removes | **1** | **2** | **+1** | `kubernetes#11298` second label |
| Wait / Misc | 1 | 1 | 0 | — |
| RWMutex / Adds | 0 | 0 | 0 | — |
| RWMutex / Moves | 2 | 2 | 0 | — |
| RWMutex / Changes | 0 | 0 | 0 | — |
| RWMutex / Removes | 3 | 3 | 0 | — |
| RWMutex / Misc | 0 | 0 | 0 | — |
| Chan / Adds | 15 | 15 | 0 | — |
| Chan / Moves | 1 | 1 | 0 | — |
| Chan / Changes | 5 | 5 | 0 | — |
| Chan / Removes | 4 | 4 | 0 | — |
| Chan / Misc | 4 | 4 | 0 | — |
| Chan w/ / Adds | 6 | 6 | 0 | — |
| Chan w/ / Moves | 3 | 3 | 0 | — |
| Chan w/ / Changes | 2 | 2 | 0 | — |
| Chan w/ / Removes | **4** | **3** | **−1** | excluded `boltdb#240` |
| Chan w/ / Misc | 1 | 1 | 0 | — |
| Messaging Lib / Adds | 1 | 1 | 0 | — |
| Messaging Lib / Moves | 0 | 0 | 0 | — |
| Messaging Lib / Changes | 0 | 0 | 0 | — |
| Messaging Lib / Removes | 1 | 1 | 0 | — |
| Messaging Lib / Misc | 2 | 2 | 0 | — |
| **Total / Adds** | 31 | 31 | 0 | — |
| **Total / Moves** | 14 | 14 | 0 | — |
| **Total / Changes** | 9 | 9 | 0 | — |
| **Total / Removes** | 21 | 21 | 0 | — |
| **Total / Misc** | **10** | **9** | **−1** | the Mutex / Misc cell above |

**Four of the 35 cells differ, exactly as `docs/claims.md` and
`docs/discrepancy_analysis.md` state: Mutex / Misc (2 → 1), Wait / Remove
(1 → 2), Chan w/ / Remove (4 → 3), and the Misc total (10 → 9), which
follows the Mutex cell rather than being independent.** The Remove total is
21 on both sides because the Wait and Chan w/ deltas cancel. **31 of the 35
cells match the paper.**

## Why the cells differ

The two causes are the same two data-scope facts that explain every other
deviation in this replication, and both are documented in
`docs/discrepancy_analysis.md`:

1. **The two excluded issue-only rows.** `boltdb#392` (cause Mutex) and
   `boltdb#240` (cause Chan w/) carry an issue ID where the commit cell
   should be, so they cannot be bound to a commit and are excluded from the
   169-record inventory. The paper counted them. Losing `boltdb#392` takes
   one Mutex "Misc" fix away (2 → 1); losing `boltdb#240` takes one
   Chan w/ "Remove" fix away (4 → 3).

2. **The doubly labelled record.** `kubernetes#11298` carries both a
   `Wait` and a `ChanWith` cause, so with raw labels retained it is
   counted in the Wait row, which gives Wait / Remove one fix more than the
   paper assigns (1 → 2).

The `Remove` total is therefore 21 in both, but it is 21 *cause
assignments* on our side and 21 fixes on the paper's side: our 21 assignments
come from 20 distinct records, because `kubernetes#11298` contributes to
two cause rows.

## How to reproduce the check

~~~sh
# our side: recompute and print the cell-by-cell difference
make tables            # the "== Table 7" block

# the paper's side: the printed table, transcribed above
#   https://songlh.github.io/paper/go-study.pdf, section 5.2, Table 7
#   pdftotext -layout <paper>.pdf -   then read the table body
~~~

The three differing cells are recorded in `docs/claims.md` and
`docs/discrepancy_analysis.md`. `scripts/check_tables.py` does **not**
encode them cell by cell: it compares Tables 5 and 6 against the paper
cell by cell, and checks Table 7 for internal consistency only — its cells
must sum to 84, which is 83 blocking rows plus `kubernetes#11298` counted
under both Wait and Chan w/.
