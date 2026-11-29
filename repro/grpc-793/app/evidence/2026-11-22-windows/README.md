# grpc-793: archived Windows evidence from 2026-11-22

Published by Haotong Xie (1230022122) on 2026-11-29. These files are copies of
existing local measurements, not experiments executed on the publication date.
The environment was Windows/amd64, Go 1.12.17, `CGO_ENABLED=0`, GOPATH mode.
No Docker image was used; an image digest is therefore not applicable.

## Contents and provenance

| Directory | Source under `results/raw/grpc-793/` | Observation |
|---|---|---|
| `app-buggy/` | `app-buggy/` | 3/3 deadlock reports, exit 2 |
| `app-fixed/` | `app-fixed/` | 3/3 completions with `ORACLE:`, exit 0 |
| `app-detector/` | `app-detector/` | 1 deadlock report, detector true |
| `comparison/` | `extracted-go1.12-local/` | Separate application/model comparison: each buggy 3/3, fixed 3/3, detector 1/1 |

The three application directories contain `runs.jsonl`, `build.log`, and all
referenced stdout/stderr/stack files. The comparison includes its original
summary, stdout/stderr, build logs, and historical `run_local.sh`. Its paths
are host-specific and its final display command has an unmatched quote; it is
preserved as provenance, not offered as the portable reproduction entrypoint.
The per-trial logs precede that final display command in the script.
Use the current [application instructions](../../README.md) for a new run.

`manifest.json` records each copied file's original repository-relative path,
size, and SHA-256. The archive preserves bytes, including old absolute paths.
No dependency trees, binaries, private keys, or environment-secret files are
included. Historical JSONL rows lack the later `go111module`/`gopath` fields;
`effective-env.txt` was not present in these original directories and has not
been retroactively fabricated. The build logs record the toolchain and resolved
dependency commits; use the current runner to obtain the newer environment fields.

## Verify the copies

From the repository root, run this Python snippet (standard library only):

```python
import hashlib
import json
from pathlib import Path

root = Path('repro/grpc-793/app/evidence/2026-11-22-windows')
manifest = json.loads((root / 'manifest.json').read_text(encoding='utf-8'))
for item in manifest['files']:
    payload = (root / item['path']).read_bytes()
    assert len(payload) == item['bytes'], item['path']
    assert hashlib.sha256(payload).hexdigest() == item['sha256'], item['path']
print('Verified', len(manifest['files']), 'archived files')
```

The [results report](../../../../week3-results.md) separates these local
measurements from the Linux container run. A single shutdown workload is not
an estimate of the paper's 21-bug detector coverage or an extension result.
