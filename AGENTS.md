# AGENTS.md

## Cursor Cloud specific instructions

This is a **documentation and configuration reference repository** (AI Tools Secure Configs). It contains security-hardened configuration templates and deployment guides for AI coding tools. There is no runnable application, no build system, and no package dependencies.

### Repository structure

Each top-level directory (e.g. `claude-code/`, `cursor/`, `github-copilot/`) provides config templates and markdown guides for a specific AI tool. The `rollout-guide/` directory contains a cross-tool deployment plan.

### File types

- `.md` — Documentation and deployment checklists
- `.json` / `.jsonc` — Configuration templates
- `.yaml` / `.yml` — Configuration templates
- `.toml` — Configuration templates
- `.sh` — Example hook scripts in `claude-code/examples/hook-scripts/`
- `.mdc` — Cursor rule files

### Development workflow

There is no build or dev server. Development consists of editing documentation and config files. Run both checks before opening a pull request (Python 3.11+ and PyYAML):

```bash
python3 automation/validate_configs.py      # configs parse, relative links resolve
python3 automation/check_review_policy.py   # tier policy regression tests
```

To validate a single file:

```bash
# Validate JSON files
python3 -c "import json; json.load(open('path/to/file.json'))"

# Validate YAML files
yamllint -d relaxed path/to/file.yaml

# Validate TOML files
python3 -c "import toml; toml.load('path/to/file.toml')"

# Validate shell scripts
bash -n path/to/script.sh
```

### Tools available in the environment

- `python3` with `yaml`, `toml` packages for config validation
- `yamllint` at `~/.local/bin/yamllint`
- `bash -n` for shell script syntax checking
- `git` for version control

### Notes

- JSONC files (`.jsonc`) are commented copies of the `.json` file beside them. Change both together. `validate_configs.py` fails if they differ.
- Before adding a setting, confirm its name in the vendor documentation and link it in the pull request.
- This repo is a set of security guidelines that people read and adapt. Do not add install commands, download steps or scripts that fetch configs from it.
- Open one pull request per change. Check open pull requests first and update an existing one instead of opening a similar one.
- Add user-visible changes to `CHANGELOG.md` under the current month.
- The `claude-code/CLAUDE.md` file is a security instructions template (not project documentation for this repo itself).
- `.github/workflows/validate.yml` runs both checks on every pull request and on pushes to `main`. `config-discovery.yml` is started manually.
