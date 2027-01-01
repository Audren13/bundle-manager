# 01 - Requirements & Scope: bundle_manager

## Mission
Offline portable workspace archive bundler, SHA-256 manifest verifier, and air-gapped installer.

## Core Requirements
- Provide deterministic, idempotent CLI (--tool-manifest, --tool-execute, --dry-run) and GUI execution.
- Keep all temporary staging inside workspace-scoped .tmp/ directories and maintain UTF-8 No-BOM + LF hygiene.
