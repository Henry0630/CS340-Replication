"""Exercise the real application launcher without Docker, Go or network access."""

import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
RUNNER = "repro/grpc-793/app/reproduce.sh"
GIT_BASH = Path("C:/Program Files/Git/bin/bash.exe")
BASH = str(GIT_BASH) if os.name == "nt" and GIT_BASH.exists() else shutil.which("bash")


@unittest.skipUnless(BASH, "Bash is required for the application-launcher check")
class ApplicationLauncherTests(unittest.TestCase):
    def bash_path(self, path):
        if os.name != "nt":
            return str(path)
        return subprocess.check_output(
            [BASH, "-c", 'cygpath -u "$1"', "path", str(path)], text=True
        ).strip()

    def invoke(self, arguments):
        with tempfile.TemporaryDirectory(prefix="cs340-launcher-") as folder:
            root = Path(folder)
            docker = root / "docker"
            docker.write_text(
                '#!/usr/bin/env bash\n'
                'if [ "$1" = image ]; then\n'
                '  printf "mock-image-id\\n"\n'
                '  exit 0\n'
                'fi\n'
                'printf "%s\\0" "$@" > "$DOCKER_ARGV"\n',
                encoding="utf-8", newline="\n",
            )
            docker.chmod(0o755)
            record = root / "argv.bin"
            env = os.environ.copy()
            env.pop("CS340_IN_CONTAINER", None)
            env["DOCKER_ARGV"] = self.bash_path(record)
            result = subprocess.run(
                [BASH, "-c", 'export PATH="$1:$PATH"; shift; exec bash "$@"',
                 "launcher-test", self.bash_path(root), RUNNER, *arguments],
                cwd=ROOT, env=env, capture_output=True, text=True,
            )
            forwarded = (
                record.read_bytes().decode("utf-8").rstrip("\0").split("\0")
                if record.exists() else []
            )
            return result, forwarded

    def test_all_arguments_reach_the_container_without_splitting(self):
        for variant, mode, runs in (
            ("buggy", "symptom", "3"),
            ("fixed", "symptom", "3"),
            ("buggy", "deadlock", "1"),
        ):
            with self.subTest(variant=variant, mode=mode):
                arguments = ["--variant", variant, "--mode", mode, "--runs", runs,
                             "--timeout", "10", "--output", "results/raw/with spaces"]
                result, forwarded = self.invoke(arguments)
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn(RUNNER, forwarded)
                index = forwarded.index(RUNNER)
                self.assertEqual(forwarded[index + 1:], arguments)
                self.assertIn("CS340_IN_CONTAINER=1", forwarded)

    def test_invalid_input_is_rejected_before_docker(self):
        result, forwarded = self.invoke(["--variant", "buggy"])
        self.assertEqual(result.returncode, 2)
        self.assertIn("all of --variant", result.stderr)
        self.assertEqual(forwarded, [])


if __name__ == "__main__":
    unittest.main()
