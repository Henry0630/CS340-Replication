#!/usr/bin/env python3
"""Run C1/C2 on both grpc-793 workloads in one legacy Linux image.

The existing Go 1.22 runner is unchanged. This runner uses GOPATH mode and
Go 1.12-compatible build flags, and records race and deadlock reports separately.
Only Python's standard library is required.
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
from pathlib import Path
import shutil
import signal
import subprocess
import tempfile
import time

ROOT = Path(__file__).resolve().parents[2]
BUGGY = "7c6103d142da5fd11a36964c3a42cf698056b00b"
FIXED = "5a547ed72c09faf4050739d54caea1d51f4d276d"
CASES = (("buggy", "symptom"), ("fixed", "symptom"),
         ("buggy", "deadlock"), ("buggy", "race"))
DEADLOCK = "fatal error: all goroutines are asleep - deadlock!"
RACE = "WARNING: DATA RACE"


def utc_now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def capture(command):
    return subprocess.check_output(command, cwd=ROOT, text=True).strip()


def classify(stdout, stderr, returncode, timed_out, variant, mode):
    deadlock = DEADLOCK in stderr
    race = RACE in stderr
    oracle = any(line.startswith("ORACLE:") for line in stdout.splitlines())
    reached_second = ("GracefulStop call 2 begin" in stdout
                      or "WORKLOAD: second GracefulStop" in stdout)
    mutex_stack = ("GracefulStop" in stderr and
                   ("sync.(*Mutex).Lock" in stderr or "sync.runtime_SemacquireMutex" in stderr))
    if timed_out:
        status = "timeout"
    elif deadlock:
        status = "deadlock_reported"
    elif race:
        status = "race_reported"
    elif returncode == 0 and oracle:
        status = "completed"
    else:
        status = "unexpected_failure"
    # A watchdog timeout alone is not evidence of the intended mutex bug.
    trigger = variant == "buggy" and reached_second and not oracle and (
        deadlock or (timed_out and mutex_stack))
    return {
        "status": status, "trigger_observed": trigger,
        "deadlock_reported": deadlock, "race_reported": race,
        "detector_detected": (deadlock if mode == "deadlock" else
                              race if mode == "race" else None),
        "reached_second_call": reached_second, "mutex_wait_in_stack": mutex_stack,
        "oracle_completed": oracle,
    }


def run_trial(command, folder, trial, timeout, variant, mode):
    stem = "run-%03d" % trial
    started = utc_now()
    begin = time.monotonic()
    timed_out = False
    with (folder / (stem + ".stdout")).open("wb") as out, \
            (folder / (stem + ".stderr")).open("wb") as err:
        process = subprocess.Popen(command, cwd=ROOT, stdout=out, stderr=err,
                                   start_new_session=True)
        try:
            process.wait(timeout=timeout)
        except subprocess.TimeoutExpired:
            timed_out = True
            # Go writes its goroutine stacks on SIGQUIT. This is a watchdog
            # action, not an automatic runtime deadlock report.
            os.killpg(process.pid, signal.SIGQUIT)
            try:
                process.wait(timeout=2)
            except subprocess.TimeoutExpired:
                os.killpg(process.pid, signal.SIGKILL)
                process.wait()
    duration = round(time.monotonic() - begin, 3)
    stdout = (folder / (stem + ".stdout")).read_text(errors="replace")
    stderr = (folder / (stem + ".stderr")).read_text(errors="replace")
    stack_at = next((i for i, line in enumerate(stderr.splitlines())
                     if line.startswith(("SIGQUIT", "fatal error:", "goroutine "))), None)
    stacks = "\n".join(stderr.splitlines()[stack_at:]) + "\n" if stack_at is not None else ""
    (folder / (stem + ".stacks")).write_text(stacks, encoding="utf-8")
    return {
        "trial": trial, "variant": variant, "mode": mode,
        "started_at_utc": started, "duration_seconds": duration,
        "timeout_seconds": timeout, "exit_code": process.returncode,
        "timed_out": timed_out, "watchdog_signal": "SIGQUIT" if timed_out else None,
        "command": command,
        "artifacts": {key: stem + "." + key for key in ("stdout", "stderr", "stacks")},
        **classify(stdout, stderr, process.returncode, timed_out, variant, mode),
    }


def build(workload, variant, race, build_root, output):
    name = workload + "-" + ("race" if race else variant)
    work = build_root / name
    work.mkdir()
    log = output / (name + "-build.log")
    if workload == "model":
        binary = work / "harness-binary"
        command = ["go", "build"] + (["-race"] if race else []) + [
            "-o", str(binary), "./repro/grpc-793/harness/" + variant]
    else:
        command = ["bash", "repro/grpc-793/app/build.sh", variant, str(work),
                   "race" if race else "normal"]
        binary = work / "harness-binary"
    with log.open("w", encoding="utf-8") as handle:
        handle.write("command: " + json.dumps(command) + "\n")
        handle.flush()
        subprocess.run(command, cwd=ROOT, stdout=handle, stderr=subprocess.STDOUT, check=True)
    if workload == "app":
        shutil.copyfile(work / "effective-env.txt", output / (name + "-effective-env.txt"))
    return binary, log.name


def validate(rows, runs):
    errors = []
    for workload in ("model", "app"):
        for variant, mode in CASES:
            group = [r for r in rows if (r["workload"], r["variant"], r["mode"]) ==
                     (workload, variant, mode)]
            if len(group) != runs or sorted(r["trial"] for r in group) != list(range(1, runs + 1)):
                errors.append("missing or duplicate trials: %s %s %s" % (workload, variant, mode))
            for row in group:
                if variant == "fixed" and row["status"] != "completed":
                    errors.append("fixed control failed: %s trial %d" % (workload, row["trial"]))
                elif variant == "buggy" and not row["trigger_observed"]:
                    errors.append("mutex trigger not evidenced: %s %s trial %d" %
                                  (workload, mode, row["trial"]))
    return errors


def summarize(output, rows, environment, errors):
    lines = ["# grpc-793: legacy Linux same-image comparison (C1/C2)", "",
             "Measured at UTC: " + utc_now(), "",
             "## Environment and provenance", "", "```json",
             json.dumps(environment, ensure_ascii=False, indent=2), "```", "",
             "## Trial summary", "",
             "| Workload | Variant | Mode | Trials | Completed | Timeouts | Deadlock reports | Race reports |",
             "|---|---|---|---:|---:|---:|---:|---:|"]
    for workload in ("model", "app"):
        for variant, mode in CASES:
            group = [r for r in rows if (r["workload"], r["variant"], r["mode"]) ==
                     (workload, variant, mode)]
            counts = [len(group), sum(r["status"] == "completed" for r in group),
                      sum(r["timed_out"] for r in group), sum(r["deadlock_reported"] for r in group),
                      sum(r["race_reported"] for r in group)]
            lines.append("| %s | %s | %s | %s |" %
                         (workload, variant, mode, " | ".join(map(str, counts))))
    lines += ["", "## Every trial", "",
              "| Workload | Variant | Mode | Trial | Exit | Timeout | Deadlock | Race | Status |",
              "|---|---|---|---:|---:|---|---|---|---|"]
    for r in rows:
        lines.append("| {workload} | {variant} | {mode} | {trial} | {exit_code} | {timed_out} | "
                     "{deadlock_reported} | {race_reported} | {status} |".format(**r))
    lines += ["", "## Interpretation limits", "",
              "- Deadlock and data-race reports are separate measurements. Neither is inferred from an exit code alone.",
              "- Watchdog SIGQUIT stacks are not automatic deadlock reports. The child's exit code and timeout flag are separate.",
              "- Both workloads share one built image, Go version, CGO setting and scheduler limit.",
              "- Windows results are historical; OS and CGO still differ together across Windows and Linux.",
              "- Three repeats of one bug do not estimate detector coverage or a population success rate.",
              "- The legacy base tag and apt packages can drift; this run records its resolved base digest and built image ID.",
              "", "Validation: " + ("PASS" if not errors else "FAIL: " + "; ".join(errors)), ""]
    (output / "SUMMARY.md").write_text("\n".join(lines), encoding="utf-8")
    manifest = {str(p.relative_to(output)).replace(os.sep, "/"): hashlib.sha256(p.read_bytes()).hexdigest()
                for p in sorted(output.rglob("*")) if p.is_file() and p.name != "manifest.json"}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--runs", type=int, default=3)
    parser.add_argument("--timeout", type=int, default=10)
    args = parser.parse_args()
    if args.runs < 3 or args.timeout < 1:
        parser.error("at least three trials and a positive timeout are required")
    output = args.output.resolve()
    if output.exists() and any(output.iterdir()):
        parser.error("refusing to reuse a nonempty output directory")
    os.environ.update(GO111MODULE="off", CGO_ENABLED="1", GOMAXPROCS="4")
    version = capture(["go", "version"])
    if version != "go version go1.12.17 linux/amd64":
        parser.error("expected legacy Linux/amd64 Go 1.12.17, got " + version)
    image_id = os.environ.get("CS340_IMAGE_ID", "")
    if not image_id.startswith("sha256:"):
        parser.error("CS340_IMAGE_ID must record the built image used by both workloads")
    source_commit = os.environ.get("CS340_SOURCE_COMMIT") or capture(["git", "rev-parse", "HEAD"])
    environment = {
        "go_version": version, "goos": "linux", "goarch": "amd64",
        "go111module": "off", "cgo_enabled": "1", "gomaxprocs": 4,
        "kernel": capture(["uname", "-a"]), "gcc": capture(["gcc", "--version"]).splitlines()[0],
        "container_image": os.environ.get("CS340_IMAGE_REF"), "container_image_id": image_id,
        "base_image_digest": os.environ.get("CS340_BASE_DIGEST"),
        "harness_commit": source_commit, "workflow_run_url": os.environ.get("CS340_WORKFLOW_URL"),
        "buggy_commit": BUGGY, "fixed_commit": FIXED,
    }
    output.mkdir(parents=True, exist_ok=True)
    (output / "environment.json").write_text(json.dumps(environment, indent=2) + "\n", encoding="utf-8")
    rows = []
    with tempfile.TemporaryDirectory(prefix="grpc793-legacy-") as temporary:
        build_root = Path(temporary)
        for workload in ("model", "app"):
            binaries = {}
            for variant, mode in CASES:
                race = mode == "race"
                key = (variant, race)
                if key not in binaries:
                    binaries[key] = build(workload, variant, race, build_root, output)
                binary, build_log = binaries[key]
                group_name = workload + "-" + (variant if mode == "symptom" else mode)
                folder = output / group_name
                folder.mkdir()
                for trial in range(1, args.runs + 1):
                    row = run_trial([str(binary)], folder, trial, args.timeout, variant, mode)
                    row.update(schema_version=2, candidate_id="grpc-793", workload=workload,
                               workload_kind="extracted_model" if workload == "model" else "original_application",
                               environment=environment, build_log="../" + build_log,
                               checkout_commit=FIXED if variant == "fixed" else BUGGY,
                               binary_sha256=hashlib.sha256(binary.read_bytes()).hexdigest())
                    rows.append(row)
                    with (folder / "runs.jsonl").open("a", encoding="utf-8") as handle:
                        handle.write(json.dumps(row, sort_keys=True) + "\n")
                    print("%s %s trial %d: %s; deadlock=%s race=%s" %
                          (workload, mode, trial, row["status"], row["deadlock_reported"], row["race_reported"]), flush=True)
    errors = validate(rows, args.runs)
    summarize(output, rows, environment, errors)
    if errors:
        raise SystemExit("; ".join(errors))


if __name__ == "__main__":
    main()
