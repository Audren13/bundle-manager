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
