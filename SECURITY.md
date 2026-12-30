# Security policy

## What to report

- A configuration that permits something its documentation says it blocks
- A bypass of a deny rule, sandbox setting or hook script in this repository
- A credential or other sensitive value committed by mistake

Report vulnerabilities in the AI tools themselves to the vendor, not here.

## How to report

If the **Security** tab offers **Report a vulnerability**, use it to report privately.

Otherwise, open an issue that names the affected file and asks for a private contact. Leave out exploit details and any sensitive values.

Please include, once you have a private channel, the tool and version, operating system, tier, and the steps to reproduce with synthetic data.

## Supported versions

Fixes are made on `main`. Older copies are not maintained.

## Using this repository safely

This project is guidance, not a package or an update channel. Do not point device management, scripts or pipelines at it. Keep your own reviewed policy in a repository you control, and treat any change you take from here like other third-party code: read it, confirm it in the vendor documentation and test it.
