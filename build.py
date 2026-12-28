#!/usr/bin/env python3
"""Standalone PyInstaller builder for bundle_manager."""
import subprocess, sys
from pathlib import Path

def main() -> int:
    root = Path(__file__).resolve().parent
    cmd = [sys.executable, "-m", "PyInstaller", "--onefile", "--clean", "--name", "bundle_manager", str(root / "src/bundle_manager/__main__.py")]
    return subprocess.call(cmd, cwd=str(root))

if __name__ == "__main__":
    raise SystemExit(main())
