#!/usr/bin/env python3
"""bundle_manager - Cross-platform selective ecosystem bundler & unattended profile customizer (ForgeTool v1.0)."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tarfile
from typing import Any
import zipfile

TOOL_ID = "bundle_manager"
TOOL_NAME = "Ecosystem Bundle Manager"
TOOL_VERSION = "0.1.0"
REPO_ROOT = Path(__file__).resolve().parent


def build_tool_manifest() -> dict[str, Any]:
    return {
        "schema_version": "forge-tool-1.0",
        "tool_id": TOOL_ID,
        "name": TOOL_NAME,
        "version": TOOL_VERSION,
        "entrypoint": "bundle_manager.py",
        "description": "Selects ecosystem modules, customizes setup profiles for unattended installs, and builds portable archives.",
        "capabilities": ["list_modules", "list_profiles", "customize_profile", "build_bundle"],
        "cli": {
            "manifest_flag": "--tool-manifest",
            "gui_flag": "--gui",
        },
    }


def discover_modules(base_dir: Path) -> list[dict[str, str]]:
    candidates = [
        ("devforge", "devforge", "Workstation & Workspace Orchestrator (core)"),
        ("my_ws", "devforge/tests/my_ws", "Reference Multi-Project Workspace"),
        ("glxgears", "devforge/tests/my_ws/projects/glxgears", "Reference OpenGL/C++/Conan Project"),
        ("setup_manager", "setup_manager", "Cross-Platform Ecosystem Setup & Pre-Flight Manager"),
        ("bundle_manager", "bundle_manager", "Cross-Platform Ecosystem Bundler & Profile Customizer"),
        ("sysforge", "sysforge", "OS Hardware, Driver & Maintenance Toolkit"),
        ("compiler_manager", "compiler_manager", "C/C++ Compiler Provisioner"),
        ("credentials_manager", "credentials_manager", "OS Keyring & SSH Credentials Manager"),
        ("env_manager", "env_manager", "Declarative Environment & PATH Manager"),
        ("python_manager", "python_manager", "Multi-Version Python Bootstrapper"),
        ("shell_manager", "shell_manager", "Cross-Platform Shell & Prompt Manager"),
        ("toolchain_manager", "toolchain_manager", "Developer CLI & Build Toolchain Installer"),
        ("vscode_manager", "vscode_manager", "VS Code & Extension Provisioner"),
        ("workspace_manager", "workspace_manager", "3-Layer Multi-Project Workspace Manager"),
        ("project_bootstrap", "project_bootstrap", "Spec-First Project Scaffolder"),
        ("project_migrator", "project_migrator", "Repository Governance Auditor & Migrator"),
        ("discussion_bootstrap", "discussion_bootstrap", "AI Context Handoff & Session Bootstrapper"),
        ("snapshot_manager", "snapshot_manager", "Deterministic Snapshot & Diff Generator"),
        ("chatbridge", "chatbridge", "Cross-Platform Web & AI CLI/SDK Bridge"),
    ]
    found: list[dict[str, str]] = []
    seen: set[str] = set()
    for mod_id, rel, desc in candidates:
        p = base_dir / rel
        if p.is_dir() and (p / ".git").exists():
            found.append({"id": mod_id, "rel_path": rel, "description": desc})
            seen.add(mod_id)
    mp = base_dir / "devforge" / "plugins.manifest.json"
    if mp.is_file():
        pdata = json.loads(mp.read_text(encoding="utf-8"))
        for plg in pdata.get("plugins", []):
            pid = str(plg.get("id", ""))
            if pid and pid not in seen:
                pdir = (base_dir / "devforge" / str(plg.get("local_path", f"../{pid}"))).resolve()
                if pdir.is_dir() and (pdir / ".git").exists():
                    rel_p = pdir.relative_to(base_dir).as_posix()
                    found.append({"id": pid, "rel_path": rel_p, "description": f"{pid} ForgeTool v1.0 plugin"})
                    seen.add(pid)
    return found


def discover_profiles(base_dir: Path) -> list[dict[str, Any]]:
    prof_dir = base_dir / "devforge" / "workbench" / "configs" / "profiles"
    profiles: list[dict[str, Any]] = []
    if not prof_dir.is_dir():
        return profiles
    for pf in sorted(prof_dir.glob("*.json")):
        try:
            data = json.loads(pf.read_text(encoding="utf-8"))
        except Exception:
            continue
        tasks = data.get("tasks", {}) if isinstance(data.get("tasks"), dict) else {}
        enabled = [k for k, v in tasks.items() if isinstance(v, dict) and v.get("enabled", True)]
        profiles.append({
            "name": pf.name,
            "path": str(pf),
            "description": str(data.get("description") or data.get("name") or pf.stem),
            "enabled_tasks": enabled,
            "raw": data,
        })
    return profiles


BOOTSTRAP_PS1 = """<#
.SYNOPSIS
    Minimal Windows Python bootstrapper that hands off to setup_manager.py.
#>
[CmdletBinding()]
param([string]$DefaultTargetRoot = $PSScriptRoot)
$ErrorActionPreference = "Stop"

function Test-RealPython {
    $prev = $ErrorActionPreference; $ErrorActionPreference = "Continue"
    try {
        $out = & python -c "import sys; print(sys.version)" 2>$null
        return ($LASTEXITCODE -eq 0 -and -not [string]::IsNullOrWhiteSpace($out))
    } catch { return $false } finally { $ErrorActionPreference = $prev }
}

if (-not (Test-RealPython)) {
    Write-Host "No real Python installation detected." -ForegroundColor Yellow
    winget search --id Python.Python. --source winget
    $ver = Read-Host "Python version to install (e.g. 3.13) [default: 3.13]"
    if ([string]::IsNullOrWhiteSpace($ver)) { $ver = "3.13" }
    $sc = Read-Host "Install scope: [U]ser or [M]achine [default: U]"
    $wScope = if ($sc -match "^[Mm]") { "machine" } else { "user" }
    $parts = $ver.Trim().Split(".")
    $pkgId = "Python.Python.$($parts[0]).$($parts[1])"
    $wArgs = @("install","--id",$pkgId,"-e","--source","winget","--scope",$wScope,"--silent","--accept-package-agreements","--accept-source-agreements")
    if ($parts.Count -ge 3) { $wArgs += @("--version", $ver.Trim()) }
    & winget @wArgs
    if ($LASTEXITCODE -ne 0) { throw "winget failed to install $pkgId" }
    $env:Path = [System.Environment]::GetEnvironmentVariable("Path","User") + ";" + [System.Environment]::GetEnvironmentVariable("Path","Machine")
}

Write-Host "[OK] Active Python: $(& python --version 2>&1)" -ForegroundColor Green
$sm = Join-Path $PSScriptRoot "setup_manager\\setup_manager.py"
if (Test-Path $sm) {
    $go = Read-Host "Launch setup_manager.py now? [Y/n] [default: Y]"
    if ([string]::IsNullOrWhiteSpace($go) -or $go -match "^[Yy]") {
        $tr = Read-Host "Target workspace root [default: $DefaultTargetRoot]"
        if ([string]::IsNullOrWhiteSpace($tr)) { $tr = $DefaultTargetRoot }
        $unatt = if (Test-Path (Join-Path $PSScriptRoot "bundle.manifest.json")) { Read-Host "Use unattended bundle.manifest.json settings? [Y/n] [default: Y]" } else { "n" }
        $pyArgs = @($sm, "--target-root", $tr, "--bundle-root", $PSScriptRoot)
        if ([string]::IsNullOrWhiteSpace($unatt) -or $unatt -match "^[Yy]") {
            $pyArgs += "--unattended"
        } else {
            $pol = Read-Host "Existing tool policy [skip/ask/force] [default: skip]"
            if ([string]::IsNullOrWhiteSpace($pol)) { $pol = "skip" }
            $pyArgs += @("--existing-policy", $pol, "--init-git")
        }
        & python @pyArgs
    }
}
"""

BOOTSTRAP_SH = """#!/usr/bin/env bash
set -euo pipefail
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

if ! command -v python3 >/dev/null 2>&1; then
    echo "python3 not found on PATH."
    read -r -p "Install python3 via system package manager now? [Y/n]: " ans
    if [[ -z "${ans}" || "${ans}" =~ ^[Yy] ]]; then
        if command -v apt-get >/dev/null 2>&1; then
            sudo apt-get update && sudo apt-get install -y python3 python3-venv python3-pip
        elif command -v dnf >/dev/null 2>&1; then
            sudo dnf install -y python3 python3-pip
        elif command -v pacman >/dev/null 2>&1; then
            sudo pacman -Sy --noconfirm python python-pip
        elif command -v brew >/dev/null 2>&1; then
            brew install python
        else
            echo "No supported package manager (apt/dnf/pacman/brew) found. Install Python 3.11+ manually." >&2
            exit 1
        fi
    fi
fi

echo "[OK] Active Python: $(python3 --version)"
SM="${SCRIPT_DIR}/setup_manager/setup_manager.py"
if [[ -f "${SM}" ]]; then
    read -r -p "Launch setup_manager.py now? [Y/n]: " go
    if [[ -z "${go}" || "${go}" =~ ^[Yy] ]]; then
        read -r -p "Target workspace root [default: ${SCRIPT_DIR}]: " tr
        tr="${tr:-${SCRIPT_DIR}}"
        if [[ -f "${SCRIPT_DIR}/bundle.manifest.json" ]]; then
            python3 "${SM}" --target-root "${tr}" --bundle-root "${SCRIPT_DIR}" --unattended
        else
            python3 "${SM}" --target-root "${tr}" --bundle-root "${SCRIPT_DIR}" --existing-policy skip --init-git
        fi
    fi
fi
"""


def customize_profile_interactive(base_dir: Path) -> tuple[dict[str, Any] | None, dict[str, Any]]:
    profiles = discover_profiles(base_dir)
    if not profiles:
        return None, {"existing_policy": "skip", "skip_toolchain": False, "skip_build": False, "init_git": True}

    print("\n=== Available Setup Profiles ===")
    for idx, pr in enumerate(profiles, 1):
        print(f"  [{idx}] {pr['name']} -- {pr['description']} ({len(pr['enabled_tasks'])} tasks)")

    pick = input("Select base profile number to load & customize (or Enter for default): ").strip()
    custom_prof: dict[str, Any] | None = None
    if pick.isdigit() and 1 <= int(pick) <= len(profiles):
        chosen = profiles[int(pick) - 1]
        custom_prof = json.loads(json.dumps(chosen["raw"]))
        print(f"Loaded profile: {chosen['name']}")
        tasks = custom_prof.get("tasks", {})
        if isinstance(tasks, dict):
            for tname, tcfg in tasks.items():
                if not isinstance(tcfg, dict):
                    continue
                cur_en = bool(tcfg.get("enabled", True))
                ans = input(f"  Enable task '{tname}'? [{'Y/n' if cur_en else 'y/N'}]: ").strip().lower()
                if ans in ("y", "yes"):
                    tcfg["enabled"] = True
                elif ans in ("n", "no"):
                    tcfg["enabled"] = False
            pm = tasks.get("python_manager", {})
            if isinstance(pm, dict) and pm.get("enabled") and isinstance(pm.get("params"), dict):
                cur_v = str(pm["params"].get("version", ""))
                nv = input(f"  Python version in profile [current: {cur_v or 'default'}]: ").strip()
                if nv:
                    pm["params"]["version"] = nv

    pol = input("Unattended already-installed tool policy [skip/ask/force] [default: skip]: ").strip().lower()
    if pol not in ("skip", "ask", "force"):
        pol = "skip"
    skip_tc = input("Skip system toolchain & VS Code installs in unattended run? [y/N]: ").strip().lower() in ("y", "yes")
    skip_bd = input("Skip C++/Conan & PyInstaller builds in unattended run? [y/N]: ").strip().lower() in ("y", "yes")
    init_gt = input("Initialize local Git repositories on target? [Y/n]: ").strip().lower() not in ("n", "no")

    opts = {
        "existing_policy": pol,
        "skip_toolchain": skip_tc,
        "skip_build": skip_bd,
        "init_git": init_gt,
    }
    return custom_prof, opts


def build_bundle(
    base_dir: Path,
    out_archive: Path,
    selected_ids: list[str] | None = None,
    custom_profile: dict[str, Any] | None = None,
    unattended_opts: dict[str, Any] | None = None,
) -> Path:
    all_mods = discover_modules(base_dir)
    by_id = {m["id"]: m for m in all_mods}
    if not selected_ids or selected_ids == ["all"]:
        chosen_mods = all_mods
    else:
        chosen_mods = [by_id[mid] for mid in selected_ids if mid in by_id]
        for req in ("devforge", "setup_manager"):
            if req in by_id and not any(m["id"] == req for m in chosen_mods):
                chosen_mods.insert(0, by_id[req])

    stage = base_dir / "_bundle_stage"
    if stage.exists():
        shutil.rmtree(stage)
    stage.mkdir(parents=True)

    # Sort parent paths before nested paths (devforge -> devforge/tests/my_ws -> glxgears)
    chosen_mods.sort(key=lambda m: len(Path(m["rel_path"]).parts))
    for mod in chosen_mods:
        src_repo = base_dir / mod["rel_path"]
        dst_dir = stage / mod["rel_path"]
        dst_dir.mkdir(parents=True, exist_ok=True)
        tmp_tar = stage / "_tmp.tar"
        subprocess.run(["git", "-C", str(src_repo), "archive", "--format=tar", "-o", str(tmp_tar), "HEAD"], check=True)
        with tarfile.open(tmp_tar, "r") as tf:
            tf.extractall(dst_dir)
        tmp_tar.unlink(missing_ok=True)
        print(f"[EXPORTED] {mod['rel_path']}")

    manifest: dict[str, Any] = {
        "schema_version": "ecosystem-bundle-1.0",
        "modules": [m["id"] for m in chosen_mods],
        "unattended": unattended_opts or {"existing_policy": "skip", "skip_toolchain": False, "skip_build": False, "init_git": True},
    }
    if custom_profile is not None:
        cprof_rel = "devforge/workbench/configs/profiles/custom-unattended.json"
        cprof_path = stage / cprof_rel
        cprof_path.parent.mkdir(parents=True, exist_ok=True)
        cprof_path.write_text(json.dumps(custom_profile, indent=2) + "\n", encoding="utf-8", newline="\n")
        manifest["custom_profile"] = cprof_rel

    (stage / "bundle.manifest.json").write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8", newline="\n")
    (stage / "Bootstrap-Python.ps1").write_text(BOOTSTRAP_PS1, encoding="utf-8", newline="\n")
    (stage / "bootstrap-python.sh").write_text(BOOTSTRAP_SH, encoding="utf-8", newline="\n")

    qs = (
        "# DevForge & SysForge Ecosystem - Portable Bundle\n\n"
        "## Quick Start\n"
        "- **Windows:** `powershell -ExecutionPolicy Bypass -File .\\Bootstrap-Python.ps1`\n"
        "- **Linux / macOS:** `bash ./bootstrap-python.sh`\n"
        "- **Direct Python Setup (if Python 3.11+ is already installed):**\n"
        "  `python setup_manager/setup_manager.py --target-root <TargetDir> --bundle-root . --unattended`\n"
    )
    (stage / "QUICKSTART.md").write_text(qs, encoding="utf-8", newline="\n")

    out_archive.parent.mkdir(parents=True, exist_ok=True)
    if out_archive.exists():
        out_archive.unlink()
    if out_archive.name.endswith(".tar.gz") or out_archive.name.endswith(".tgz"):
        with tarfile.open(out_archive, "w:gz") as tf:
            for item in stage.iterdir():
                tf.add(item, arcname=item.name)
    else:
        with zipfile.ZipFile(out_archive, "w", compression=zipfile.ZIP_DEFLATED) as zf:
            for p in stage.rglob("*"):
                if p.is_file():
                    zf.write(p, arcname=p.relative_to(stage).as_posix())

    shutil.rmtree(stage)
    size_mb = out_archive.stat().st_size / (1024 * 1024)
    print(f"\n[ARCHIVE CREATED] {out_archive} ({size_mb:.2f} MB)")
    return out_archive


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=f"{TOOL_NAME} (ForgeTool v1.0)")
    ap.add_argument("--tool-manifest", action="store_true", help="Print ForgeTool v1.0 JSON manifest and exit")
    ap.add_argument("--gui", action="store_true", help="Launch interactive configurator")
    ap.add_argument("--base-dir", default=str(REPO_ROOT.parent), help="Root folder containing ecosystem repositories")
    ap.add_argument("--list-modules", action="store_true", help="List available ecosystem modules")
    ap.add_argument("--list-profiles", action="store_true", help="List available setup profiles")
    ap.add_argument("--modules", default="all", help="Comma-separated module IDs to package (or 'all')")
    ap.add_argument("--interactive", action="store_true", help="Interactively choose modules and customize unattended profile")
    ap.add_argument("--out", default="", help="Output archive path (.zip or .tar.gz)")
    args = ap.parse_args(argv)

    if args.tool_manifest:
        print(json.dumps(build_tool_manifest(), indent=2))
        return 0

    base = Path(args.base_dir).resolve()
    if args.list_modules:
        for idx, m in enumerate(discover_modules(base), 1):
            print(f"  [{idx:2d}] {m['id']:<22} -> {m['description']}")
        return 0

    if args.list_profiles:
        for idx, p in enumerate(discover_profiles(base), 1):
            print(f"  [{idx}] {p['name']:<44} -> {p['description']}")
        return 0

    selected_ids = [s.strip() for s in args.modules.split(",") if s.strip()]
    custom_prof: dict[str, Any] | None = None
    unattended_opts: dict[str, Any] | None = None

    if args.interactive or args.gui:
        mods = discover_modules(base)
        print("\n=== Available Ecosystem Modules ===")
        for idx, m in enumerate(mods, 1):
            print(f"  [{idx:2d}] {m['id']:<22} -> {m['description']}")
        raw_sel = input("Enter module numbers/IDs to bundle (comma-separated, or 'all') [default: all]: ").strip()
        if raw_sel and raw_sel.lower() != "all":
            chosen: list[str] = []
            for tok in raw_sel.split(","):
                tok = tok.strip()
                if tok.isdigit() and 1 <= int(tok) <= len(mods):
                    chosen.append(mods[int(tok) - 1]["id"])
                elif tok:
                    chosen.append(tok)
            selected_ids = chosen
        custom_prof, unattended_opts = customize_profile_interactive(base)

    out_path = Path(args.out).resolve() if args.out else (base / "devforge_ecosystem_bundle.zip")
    build_bundle(base, out_path, selected_ids=selected_ids, custom_profile=custom_prof, unattended_opts=unattended_opts)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
