# Contributing

Thanks for helping improve these configurations. Small, focused pull requests are the easiest to review.

## Good contributions

- Fix a setting that is wrong, renamed or no longer supported.
- Add a control that a vendor has recently released.
- Add a tool that isn't covered yet.
- Make a guide or rationale clearer.

For a new tool or a change to a tier's defaults, open an issue first so the approach can be agreed.

## Changing a configuration

1. Link the vendor documentation for the setting in your pull request.
2. Update every tier the change affects, and explain any tier you leave alone.
3. Update the tool's rationale document: what the setting does, the threat it addresses and what goes wrong without it.
4. Use placeholders for hostnames, organization names and identities. Never commit real credentials.

5. If the file has a commented `.jsonc` copy, change both.
6. Add a line to `CHANGELOG.md` under the current month.

## Adding a tool

Create a folder with:

- `README.md`, including file locations and a deployment checklist
- `examples/` with Strict, Moderate and Baseline files
- `examples/settings-rationale.md`

Then add the tool to the tables in the main [README](README.md).

## Before you open a pull request

You need Python 3.11 or later and PyYAML.

```bash
python3 -m pip install pyyaml
python3 automation/validate_configs.py
python3 automation/check_review_policy.py
```

The first command after the install checks that configs parse, commented copies match and links resolve. The second runs the policy regression tests. Both also run on every pull request.

Contributions are licensed under the [MIT License](LICENSE).
