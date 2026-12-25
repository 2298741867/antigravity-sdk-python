# Copyright 2026 Izzuddin Stonewall Slaton with Gemini
# Licensed under the Apache License, Version 2.0 (the "License");
# http://www.apache.org/licenses/LICENSE-2.0

import subprocess
import sys


def run_on_colab(code: str, session: str = "work", timeout: int = 180) -> str:
    proc = subprocess.run(
        ["colab", "exec", "-s", session, "--timeout", str(timeout)],
        input=code,
        text=True,
        capture_output=True,
    )
    return proc.stdout if proc.returncode == 0 else proc.stderr

if __name__ == "__main__":
    cmd = " ".join(sys.argv[1:]) or 'print("iZ.WorlD Colab Bridge: ONLINE [Apache-2.0]")'
    print(run_on_colab(cmd))
