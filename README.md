# bundle_manager (`ForgeTool v1.0`)

Cross-platform selective ecosystem bundler and unattended setup profile customizer.

## Key Features
- **Selective Module Packaging (`--list-modules`, `--modules`):** Exports clean `git archive` source trees for chosen ecosystem repositories.
- **Interactive Profile Customizer (`--list-profiles`, `--interactive`):** Loads existing `devforge` profiles, toggles tasks/versions, configures unattended policies (`skip|ask|force`), and saves `custom-unattended.json` + `bundle.manifest.json`.
- **Cross-Platform Archives (`--out`):** Generates `.zip` or `.tar.gz` bundles embedding minimal native bootstrappers (`Bootstrap-Python.ps1` and `bootstrap-python.sh`).

## CLI Usage
```bash
python bundle_manager.py --tool-manifest
python bundle_manager.py --list-modules
python bundle_manager.py --list-profiles
python bundle_manager.py --interactive --out ./devforge_ecosystem_bundle.zip
```

## CLI Reference (Auto-Generated)

<!-- AUTO-GENERATED-CLI-HELP:START -->
```text
usage: bundle_manager.py [-h] [--tool-manifest] [--gui] [--base-dir BASE_DIR]
                         [--list-modules] [--list-profiles]
                         [--modules MODULES] [--interactive] [--out OUT]

Ecosystem Bundle Manager (ForgeTool v1.0)

options:
  -h, --help           show this help message and exit
  --tool-manifest      Print ForgeTool v1.0 JSON manifest and exit
  --gui                Launch interactive configurator
  --base-dir BASE_DIR  Root folder containing ecosystem repositories
  --list-modules       List available ecosystem modules
  --list-profiles      List available setup profiles
  --modules MODULES    Comma-separated module IDs to package (or 'all')
  --interactive        Interactively choose modules and customize unattended
                       profile
  --out OUT            Output archive path (.zip or .tar.gz)
```
<!-- AUTO-GENERATED-CLI-HELP:END -->
