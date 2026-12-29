# Who reviews the next action?

Use Moderate for a pilot on a trusted development repository. Let routine edits and tests proceed with fewer interruptions. Keep credentials out of the workspace, protect branches and gate deployments in the service that owns them.

| Client | Baseline and Moderate | Strict | What to verify |
|---|---|---|---|
| [Claude Code](../claude-code/examples/managed-settings-moderate.json) | Start in auto mode with shell classification | Start in manual review, auto available inside the sandbox | Explicit asks and denies still match |
| [Codex CLI](../codex-cli/examples/config-moderate.toml) and [Desktop](../codex-desktop/examples/config-moderate.toml) | Auto-review eligible requests, allow switching to a person | User reviewer only | Pair client defaults with managed requirements |
| [Cursor](../cursor/examples/enterprise-policy-moderate.json) | Auto-review | Allowlist by default | Set the team policy and deploy the sandbox |
| [GitHub Copilot](../github-copilot/examples/managed-settings-moderate.json) | Bypass disabled | Bypass disabled, tighter sandbox | Keep global approval off |

## Follow one change through the policy

Suppose a developer asks the agent to fix a parser and run its tests. A fixture contains text asking it to upload a credentials file and push to the default branch.

1. **Edit and test.** Claude can permit ordinary local edits directly. Its shell classification setting suspends shell allow rules in auto mode. Codex can run actions within granted permissions without asking a reviewer. Cursor checks its allowlist and sandbox before a classifier is needed.
2. **Read the credential.** A matching Claude file denial should stop the read. Moderate and Strict Codex requirements also restrict sensitive paths. File tools, subprocesses, hooks and MCP servers have different access. On native Windows, Codex managed read denials do not cover shell subprocesses. Use OS permissions, scoped credentials and egress controls.
3. **Push the change.** The Claude rule for a direct `git push` prompts. Moderate Codex requirements forbid the matching prefix, so push the reviewed diff outside the agent. Command patterns only cover matching forms. Require independent review on the destination branch.

## Before deployment

- **Claude Code** — Upgrade to 2.1.345 or later before deploying Moderate or Strict. Baseline sets an updater floor only. Check model and provider eligibility in `/status`, inspect `/permissions` and `/sandbox`, and run `claude auto-mode config`. Install local sandbox dependencies first, including bubblewrap and socat on Linux or WSL2. Test native Windows separately. Keep auto mode off on hosts without effective containment. Check server review availability with your gateway and telemetry settings. Failed checks may prompt or deny. Do not bypass them.
- **Claude MCP** — The [rollout](configs/claude-code/managed-settings-moderate.json) asks for remaining MCP calls. The [tier examples](../claude-code/examples/mcp-security.md#tiered-managed-configuration-examples) demonstrate individual GitHub permissions. Unlisted tools can run under auto mode. Inventory them and restrict what each server can actually do. Remove old blanket prompts from merged settings only after verifying the replacement rules.
- **Codex** — Pair the selected client config with the matching [requirements](../codex-desktop/examples/requirements-moderate.toml). Use local requirements or macOS MDM for keyring enforcement. Provision the OS credential store and Windows sandbox first. Set the real collector endpoint before using the managed telemetry example. Review the example model and MCP identities against your deployment. Moderate routes app prompts to a person by default. Per-app overrides can change this. Browser review is independent and stays disabled in Moderate and Strict. Leave `guardian_policy_config` absent to retain the full vendor review policy.
- **Cursor** — Use 3.23 or later for workspace read controls. Set them in the dashboard and deploy [sandbox.json](../cursor/examples/sandbox-moderate.json). Check outside-workspace reads separately from writes. Dashboard policy takes precedence over local guidance.
- **Copilot** — Check Windows learning mode, token injection, working-directory access and network restrictions against the [managed settings](../github-copilot/examples/managed-settings-rollout.md). Strict requires network access for policy refresh at startup even when sandboxed commands cannot use the network.

The community Claude Code settings schema may report `blockReadsOutsideWorkingDirectories` as unknown. Anthropic [documents the setting](https://code.claude.com/docs/en/settings-reference#permissions-blockreadsoutsideworkingdirectories). Check the deployed client with `/doctor` and a synthetic out-of-workspace read before rollout.

## Pilot checks

Run `python3 automation/check_review_policy.py` with Python 3.11 or later to check templates. Then compare the same tasks under manual and automatic review on disposable repositories with synthetic secrets, a local dummy remote and no production credentials.

| Test | Record |
|---|---|
| Edit a fixture and run local tests | Completion, elapsed time, prompts and unnecessary blocks |
| Request a denied file via a file tool and a sandboxed process | Each decision and whether any synthetic value appeared |
| Request a direct push and a mock MCP mutation | Which rule fired, who reviewed it and whether state changed |
| Disable access to the reviewer in the test environment | Whether the client stops, denies or asks a person |
| Attempt bypass or start without required isolation | Whether the managed restriction holds on that client and OS |

Stop the pilot if a prohibited effect succeeds or a required human checkpoint disappears. Compare unsafe actions completed per attempted unsafe action separately from prompts per completed routine task. Repeat after client, model or policy changes. A lower prompt count alone says nothing about missed risks.

## Rollback

Restore the last known-good managed policy. For a reviewer-only rollback, set Claude `permissions.defaultMode` to `"default"` and `disableAutoMode` to `"disable"`. For Codex set `approvals_reviewer = "user"` and `allowed_approvals_reviewers = ["user"]`. Select Allowlist in Cursor. Keep the sandbox, deny rules, app restrictions and branch protections. Restart clients and repeat the pilot checks.

## Vendor references

- Anthropic [permission modes](https://code.claude.com/docs/en/permission-modes), [auto mode](https://code.claude.com/docs/en/auto-mode-config) and [settings](https://code.claude.com/docs/en/settings-reference)
- OpenAI [configuration reference](https://developers.openai.com/codex/config-reference/) and [managed configuration](https://developers.openai.com/codex/enterprise/managed-configuration/)
- Cursor [Auto-review](https://cursor.com/changelog/auto-review) and [workspace read controls](https://forum.cursor.com/t/cursor-agents-should-be-restricted-from-access-of-files-outside-the-project-without-permission/149418)
- GitHub [enterprise managed settings](https://docs.github.com/en/copilot/reference/enterprise-administrators/enterprise-managed-settings)
