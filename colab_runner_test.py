# Copyright 2026 Izzuddin Stonewall Slaton with Gemini
# Licensed under the Apache License, Version 2.0 (the "License");
# you may not use this file except in compliance with the License.

import subprocess
import unittest
from unittest.mock import patch

import colab_runner


class ColabRunnerTest(unittest.TestCase):
    def test_run_on_colab_returns_stdout_on_success(self):
        fake = subprocess.CompletedProcess(
            args=["colab", "exec"], returncode=0, stdout="ONLINE\n", stderr=""
        )
        with patch.object(subprocess, "run", return_value=fake) as mock_run:
            out = colab_runner.run_on_colab("print('ok')", session="gpu1", timeout=60)
            self.assertEqual(out, "ONLINE\n")
            mock_run.assert_called_once_with(
                ["colab", "exec", "-s", "gpu1", "--timeout", "60"],
                input="print('ok')",
                text=True,
                capture_output=True,
            )

    def test_run_on_colab_returns_stderr_on_failure(self):
        fake = subprocess.CompletedProcess(
            args=["colab", "exec"], returncode=1, stdout="", stderr="session not found\n"
        )
        with patch.object(subprocess, "run", return_value=fake):
            out = colab_runner.run_on_colab("1/0")
            self.assertEqual(out, "session not found\n")


if __name__ == "__main__":
    unittest.main()
