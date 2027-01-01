# Bundle Manager ? CLI & Configuration Reference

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

<!-- AUTO-GENERATED-PARAM-REF -->

<!-- AUTO-GENERATED-PARAM-REF:START -->
## Supported CLI / Plugin Parameters & Complete Configuration Schema

### JSON Configuration Files & Complete Key Schema

| Config File | Key Path | Type | Default / Sample | Possible Values | Purpose |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `bundle_manager/configs/bundle-manager.json` | `tool_id` | `str` | `"bundle_manager"` | Any valid value | Configuration key `tool_id`. |
| `bundle_manager/configs/bundle-manager.json` | `version` | `str` | `"0.1.0"` | Any valid value | Configuration key `version`. |
| `bundle_manager/configs/bundle-manager.json` | `defaults` | `dict` | `{}` | Any valid value | Configuration key `defaults`. |
<!-- AUTO-GENERATED-PARAM-REF:END -->
