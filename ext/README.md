# Extension: does Go 1.22's loop semantics remove the bug class the paper blames?

## Question

The paper attributes 11 of its 86 non-blocking bugs to anonymous functions that
capture a loop variable shared across iterations (Section 6.1, column *anonymous
function* of the released workbook). Go 1.22 gives each iteration its own
variable, subject to the module's `go` directive. Does that change remove the
mechanism the paper blames?

## Design — one factor

| | arm A | arm B |
|---|---|---|
| image | `golang@sha256:0c02666…` (Go 1.22.4) | identical |
| source | `ext/loopcapture/main.go` | identical file |
| `go` directive | `go 1.21` (shared loop variable) | `go 1.22` (per-iteration variable) |
| trials | 3 | 3 |

The workload in `main.go` is the smallest faithful form of the pattern: workers
registered inside a loop, released by a barrier, each recording which iteration
value it observed. The barrier removes scheduler dependence, so the observation
is deterministic rather than racy.

## What it can and cannot show

- **Can:** whether the language-semantics change removes this capture pattern,
  which is the mechanism the paper names.
- **Cannot:** stand in for rebuilding the 11 real programs. Those revisions are
  pre-modules trees; the report states this boundary next to the result.

## Result

`results/ext/loopcapture-<timestamp>.md`, written by `.github/workflows/ext.yml`.
