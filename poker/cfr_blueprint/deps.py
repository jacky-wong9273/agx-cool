"""Install numpy and a cu124 torch into the active conda env, then re-check.

This is the poker HBC installer, called so the blueprint job does not grow a
second copy of the wheel logic. It does not change that installer.
"""

from __future__ import annotations

import subprocess
import sys

from poker.caiduo_hbc.deps import python_status, run_job


def main(argv: list[str] | None = None) -> None:
    del argv
    run_job(python_status, subprocess.check_call, sys.executable)


if __name__ == "__main__":
    main()
