# Bundle Manager - CLI & Configuration Reference

<!-- AUTO-GENERATED-CLI-HELP:START -->
```text
usage: bundle_manager.py [-h] [--tool-manifest] [--tool-execute] [--dry-run]
                         [--gui] [--base-dir BASE_DIR] [--list-modules]
                         [--list-profiles] [--modules MODULES] [--interactive]
                         [--out OUT]

Ecosystem Bundle Manager (ForgeTool v1.0)

options:
  -h, --help           show this help message and exit
  --tool-manifest      Print ForgeTool v1.0 JSON manifest and exit
  --tool-execute       Execute in non-interactive ForgeTool mode
  --dry-run            Simulate archive creation without writing files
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

<!-- AUTO-GENERATED-PARAM-REF:START -->
## Supported CLI / Plugin Parameters & Complete Configuration Schema

### JSON Configuration Files & Complete Key Schema

| Config File | Key Path | Type | Default / Sample | Possible Values | Purpose |
| :--- | :--- | :---: | :--- | :--- | :--- |
| `bundle_manager/configs/bundle-manager.json` | `tool_id` | `str` | `"bundle_manager"` | Any valid value | Configuration key `tool_id`. |
| `bundle_manager/configs/bundle-manager.json` | `version` | `str` | `"0.3.0"` | Any valid value | Configuration key `version`. |
| `bundle_manager/configs/bundle-manager.json` | `defaults` | `dict` | `{}` | Any valid value | Configuration key `defaults`. |
| `bundle_manager/configs/google_search_ai_mode.json` | `profile_name` | `str` | `"google_search_ai_mode"` | Any valid value | Configuration key `profile_name`. |
| `bundle_manager/configs/google_search_ai_mode.json` | `description` | `str` | `"Project-local AI chat inspection snapshot config (<=28 KB split parts in snapshots/)."` | Any valid value | Human-readable summary describing the purpose of this configuration or manifest. |
| `bundle_manager/configs/google_search_ai_mode.json` | `snapshots_dir` | `str` | `"snapshots"` | Any valid value | Configuration key `snapshots_dir`. |
| `bundle_manager/configs/google_search_ai_mode.json` | `clean_previous` | `bool` | `true` | `true`, `false` | Configuration key `clean_previous`. |
| `bundle_manager/configs/google_search_ai_mode.json` | `split_kb` | `int` | `28` | Any valid value | Configuration key `split_kb`. |
| `bundle_manager/configs/google_search_ai_mode.json` | `scrub_secrets` | `bool` | `true` | `true`, `false` | Configuration key `scrub_secrets`. |
<!-- AUTO-GENERATED-PARAM-REF:END -->
