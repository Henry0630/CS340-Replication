"""Check evidence classification and trial accounting independently of Go/CI."""

import importlib.util
from pathlib import Path
import sys
import tempfile
import unittest

PATH = Path(__file__).resolve().parents[1] / "repro/grpc-793/legacy_compare.py"
spec = importlib.util.spec_from_file_location("legacy_compare", PATH)
runner = importlib.util.module_from_spec(spec)
spec.loader.exec_module(runner)
MARKER = "WORKLOAD: second GracefulStop\n"
STACK = "SIGQUIT\ngoroutine 1 [semacquire]:\nsync.(*Mutex).Lock()\ngrpc.(*Server).GracefulStop()\n"


class EvidenceTests(unittest.TestCase):
    def classify(self, stdout=MARKER, stderr=STACK, code=2, timed_out=True,
                 variant="buggy", mode="deadlock"):
        return runner.classify(stdout, stderr, code, timed_out, variant, mode)

    def test_watchdog_stack_is_not_an_automatic_deadlock_report(self):
        row = self.classify()
        self.assertTrue(row["trigger_observed"])
        self.assertEqual(row["status"], "timeout")
        self.assertFalse(row["deadlock_reported"])
        self.assertFalse(row["detector_detected"])

    def test_timeout_without_trigger_and_mutex_stack_is_insufficient(self):
        for stdout, stderr in (("", STACK), (MARKER, "")):
            self.assertFalse(self.classify(stdout, stderr)["trigger_observed"])

    def test_deadlock_report_and_exit_code_are_distinct(self):
        self.assertTrue(self.classify(stderr=runner.DEADLOCK, timed_out=False)["detector_detected"])
        failure = self.classify(stderr="panic: unrelated failure", timed_out=False)
        self.assertEqual(failure["status"], "unexpected_failure")
        self.assertFalse(failure["detector_detected"])

    def test_race_report_is_retained_even_if_watchdog_later_times_out(self):
        row = self.classify(stderr=runner.RACE + "\n" + STACK, mode="race")
        self.assertTrue(row["race_reported"])
        self.assertTrue(row["detector_detected"])
        self.assertFalse(row["deadlock_reported"])
        self.assertEqual(row["status"], "timeout")

    def test_deadlock_report_does_not_count_as_race_detection(self):
        row = self.classify(stderr=runner.DEADLOCK, timed_out=False, mode="race")
        self.assertTrue(row["deadlock_reported"])
        self.assertFalse(row["detector_detected"])

    def test_fixed_control_needs_successful_exit_and_oracle(self):
        good = self.classify(stdout="ORACLE: done\n", stderr="", code=0,
                             timed_out=False, variant="fixed", mode="symptom")
        self.assertEqual(good["status"], "completed")
        for stdout, code in (("", 0), ("ORACLE: done\n", 2)):
            bad = self.classify(stdout=stdout, stderr="", code=code,
                                timed_out=False, variant="fixed", mode="symptom")
            self.assertEqual(bad["status"], "unexpected_failure")

    def test_all_24_trials_are_required_without_requiring_detector_reports(self):
        rows = []
        for workload in ("model", "app"):
            for variant, mode in runner.CASES:
                for trial in range(1, 4):
                    rows.append(dict(workload=workload, variant=variant, mode=mode,
                                     trial=trial, status="completed" if variant == "fixed" else "timeout",
                                     trigger_observed=variant == "buggy", detector_detected=False))
        self.assertEqual(runner.validate(rows, 3), [])
        self.assertTrue(runner.validate(rows[:-1], 3))
        duplicate = [dict(row) for row in rows]
        duplicate[-1]["trial"] = 2
        self.assertTrue(runner.validate(duplicate, 3))
        rows[0]["trigger_observed"] = False
        self.assertTrue(runner.validate(rows, 3))

    @unittest.skipIf(sys.platform == "win32", "SIGQUIT watchdog requires Linux")
    def test_real_watchdog_captures_stacks_and_separates_child_exit(self):
        code = (
            "import signal,time,sys\n"
            "def dump(*args):\n"
            " print('SIGQUIT\\nsync.(*Mutex).Lock()\\ngrpc.(*Server).GracefulStop()', file=sys.stderr, flush=True)\n"
            " sys.exit(2)\n"
            "signal.signal(signal.SIGQUIT,dump)\n"
            "print('WORKLOAD: second GracefulStop',flush=True)\n"
            "time.sleep(30)\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            row = runner.run_trial([sys.executable, "-c", code], Path(tmp), 1, 1, "buggy", "deadlock")
            self.assertTrue(row["timed_out"])
            self.assertEqual(row["exit_code"], 2)
            self.assertTrue(row["trigger_observed"])
            self.assertFalse(row["detector_detected"])


if __name__ == "__main__":
    unittest.main()
