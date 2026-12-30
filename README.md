<p align="center">
  <img src=".github/assets/banner.svg" alt="AI Tools Secure Configs: security guidelines for configuring AI tools" width="100%">
</p>

<p align="center">
  <a href="https://github.com/packtman/AI-Tools-Secure-Configs/actions/workflows/validate.yml"><img src="https://github.com/packtman/AI-Tools-Secure-Configs/actions/workflows/validate.yml/badge.svg?branch=main" alt="Validate configs"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-blue" alt="License: MIT"></a>
  <a href="#supported-tools"><img src="https://img.shields.io/badge/tools-13-0f766e" alt="13 tools covered"></a>
  <a href="CONTRIBUTING.md"><img src="https://img.shields.io/badge/PRs-welcome-brightgreen" alt="Pull requests welcome"></a>
</p>

<p align="center">
  <a href="#about-these-guidelines">About</a> ·
  <a href="#choose-a-tier">Choose a tier</a> ·
  <a href="#supported-tools">Supported tools</a> ·
  <a href="#guides">Guides</a> ·
  <a href="#contributing">Contributing</a>
</p>

# AI Tools Secure Configs

**Security guidelines for configuring AI tools.** This project gives IT, security and platform teams practical guidance on what an AI agent should be able to read, run and send. It covers 13 tools, from Claude Code, Cursor and GitHub Copilot to the OpenAI and Claude APIs.

Each guideline has three parts:

- **Example policies** at three levels: Strict, Moderate and Baseline
- **Rationale** for the settings: what they do, the threat they address and what can break
- **Rollout advice**, such as checklists, pilot tests and rollback steps

## About these guidelines

This is guidance, not a standard, a certification or a product to install. The examples show one reasonable way to apply each control. Your risks and obligations decide what is right for you.

| Use it to | Don't use it as |
|---|---|
| Learn which controls each tool offers | Proof of compliance |
| Review your current policy for gaps | A finished policy to deploy unchanged |
| Start a discussion about acceptable risk | A replacement for vendor documentation |
| Draft your own policy | A live source for devices, scripts or pipelines |

### How to apply them

1. **Assess.** Decide what your agents can reach and what would hurt most if it leaked or changed.
2. **Compare.** Read the three levels for your tool. Where they differ is where you have a decision to make.
3. **Adapt.** Write your own policy, confirm each setting in the vendor's documentation and record your exceptions.
4. **Test.** Pilot it before wider use. The [pilot checks](rollout-guide/AUTO-REVIEW.md#pilot-checks) are a starting point.
5. **Review.** Revisit it when the tool, your risks or this guidance changes.

An AI assistant can help you compare your policy with these guidelines. Check what it suggests before you use it.

> [!IMPORTANT]
> Keep your policy in a repository you control. If your systems pulled settings straight from here, one bad change could weaken all of them.

## Choose a tier

| Tier | Best for | Trade-off |
|---|---|---|
| **Strict** | Regulated industries, sensitive code | Tightest limits, more approvals by a person |
| **Moderate** | Most enterprise teams | Balances protection with fewer interruptions |
| **Baseline** | Startups, individual developers | Essential protections only |

Start with **Moderate** for routine development. Tiers behave differently across tools, especially in who approves an action. The [review policy](rollout-guide/AUTO-REVIEW.md) compares Claude Code, Codex, Cursor and Copilot.

## Supported tools

### Coding agents and IDEs

| Tool | What it covers | Strict | Moderate | Baseline |
|---|---|---|---|---|
| [**Claude Code**](claude-code/) | Managed settings, permissions, sandbox, hooks, MCP | [managed settings](claude-code/examples/managed-settings-strict.json) | [managed settings](claude-code/examples/managed-settings-moderate.json) | [managed settings](claude-code/examples/managed-settings-baseline.json) |
| [**OpenAI Codex CLI**](codex-cli/) | Sandbox modes, approval policies, hooks | [config](codex-cli/examples/config-strict.toml) | [config](codex-cli/examples/config-moderate.toml) | [config](codex-cli/examples/config-baseline.toml) |
| [**OpenAI Codex Desktop**](codex-desktop/) (now in the ChatGPT app) | Client config, managed requirements, MDM | [config](codex-desktop/examples/config-strict.toml)<br>[requirements](codex-desktop/examples/requirements-strict.toml) | [config](codex-desktop/examples/config-moderate.toml)<br>[requirements](codex-desktop/examples/requirements-moderate.toml) | [config](codex-desktop/examples/config-baseline.toml)<br>[requirements](codex-desktop/examples/requirements-baseline.toml) |
| [**Cursor**](cursor/) | Permissions, sandbox, team policy, rules | [permissions](cursor/examples/permissions-strict.json)<br>[sandbox](cursor/examples/sandbox-strict.json)<br>[enterprise policy](cursor/examples/enterprise-policy-strict.json) | [permissions](cursor/examples/permissions-moderate.json)<br>[sandbox](cursor/examples/sandbox-moderate.json)<br>[enterprise policy](cursor/examples/enterprise-policy-moderate.json) | [permissions](cursor/examples/permissions-baseline.json)<br>[sandbox](cursor/examples/sandbox-baseline.json)<br>[enterprise policy](cursor/examples/enterprise-policy-baseline.json) |
| [**GitHub Copilot**](github-copilot/) | Managed settings, org policy, content exclusion | [managed settings](github-copilot/examples/managed-settings-strict.json)<br>[org policy](github-copilot/examples/org-policy-strict.json) | [managed settings](github-copilot/examples/managed-settings-moderate.json)<br>[org policy](github-copilot/examples/org-policy-moderate.json) | [managed settings](github-copilot/examples/managed-settings-baseline.json)<br>[org policy](github-copilot/examples/org-policy-baseline.json) |
| [**Google Gemini CLI**](gemini-cli/) | Tool restrictions, sandbox, MCP | [settings](gemini-cli/examples/settings-strict.json) | [settings](gemini-cli/examples/settings-moderate.json) | [settings](gemini-cli/examples/settings-baseline.json) |
| [**Devin Desktop**](windsurf/) (formerly Windsurf) | Enterprise policy, Cascade Hooks, RBAC | [enterprise policy](windsurf/examples/enterprise-policy-strict.json) | [enterprise policy](windsurf/examples/enterprise-policy-moderate.json) | [enterprise policy](windsurf/examples/enterprise-policy-baseline.json) |
| [**Amazon Q Developer**](amazon-q-developer/) | IAM policies, SCPs, KMS encryption | [iam policy](amazon-q-developer/examples/iam-policy-strict.json) | [iam policy](amazon-q-developer/examples/iam-policy-moderate.json) | [iam policy](amazon-q-developer/examples/iam-policy-baseline.json) |
| [**Tabnine Enterprise**](tabnine/) | Command permissions, workspace restrictions | [command permissions](tabnine/examples/command-permissions-strict.json) | [command permissions](tabnine/examples/command-permissions-moderate.json) | [command permissions](tabnine/examples/command-permissions-baseline.json) |

### Desktop apps and API platforms

| Tool | What it covers | Strict | Moderate | Baseline |
|---|---|---|---|---|
| [**Claude Desktop**](claude-desktop/) | MCP allowlists, MDM policies | [config](claude-desktop/examples/config-strict.json) | [config](claude-desktop/examples/config-moderate.json) | [config](claude-desktop/examples/config-baseline.json) |
| [**Anthropic Claude API**](claude-api/) | Workspace RBAC, rate limits, key policy | [org policy](claude-api/examples/org-policy-strict.json) | [org policy](claude-api/examples/org-policy-moderate.json) | [org policy](claude-api/examples/org-policy-baseline.json) |
| [**OpenAI API Platform**](openai-platform/) | Org RBAC, content filters, network security | [org policy](openai-platform/examples/org-policy-strict.json) | [org policy](openai-platform/examples/org-policy-moderate.json) | [org policy](openai-platform/examples/org-policy-baseline.json) |
| [**Google Gemini**](google-gemini/) | Safety settings, VPC controls, org policy | [safety settings](google-gemini/examples/safety-settings-strict.json) | [safety settings](google-gemini/examples/safety-settings-moderate.json) | [safety settings](google-gemini/examples/safety-settings-baseline.json) |

### Tool status

| Tool | Status | Tier file format |
|---|---|---|
| Claude Code | Active | Vendor format |
| OpenAI Codex CLI | Active | Vendor format |
| OpenAI Codex Desktop | Merged into the ChatGPT desktop app, July 2026 | Vendor format |
| Cursor | Active | Vendor format, except the enterprise policy |
| GitHub Copilot | Active | Vendor format for managed settings, checklist for org policy |
| Google Gemini CLI | Enterprise and paid API keys only since June 2026 | Vendor format |
| Devin Desktop | Renamed from Windsurf, June 2026 | Checklist |
| Amazon Q Developer | IDE plugins and paid plans end April 30, 2027 | Vendor format (IAM policies) |
| Tabnine Enterprise | Active | Checklist |
| Claude Desktop | Active | Vendor format for MCP settings, checklist for policy keys |
| Anthropic Claude API | Active | Checklist |
| OpenAI API Platform | Active | Checklist |
| Google Gemini | Active | Checklist |

**Vendor format** files use the syntax the product reads, so you can compare them with your own. **Checklist** files list values to set in an admin console, API or application. Each tool's README shows what was last verified and when.

> [!NOTE]
> Policy syntax differs between tools. Don't copy one tool's JSON into another.

## Guides

| Guide | Use it to |
|---|---|
| [Admin controls](admin-controls/) | Compare admin features across tools and plan SSO |
| [Enterprise rollout](rollout-guide/ROLLOUT-PLAN.md) | Roll out Claude Code, Cursor and Copilot in phases |
| [Review policy and pilot tests](rollout-guide/AUTO-REVIEW.md) | Decide who approves agent actions, test it and roll back |
| [MCP security](claude-code/examples/mcp-security.md) | Approve MCP servers and limit individual tool calls in Claude Code |
| [Claude Code hooks](claude-code/examples/hook-scripts/) | Add audit logging, secret scanning and command blocking |
| [Config discovery](automation/config-discovery/) | Track vendor documentation for changes that affect these configs |

## Security principles

1. **Least privilege.** Start restrictive and grant access only when it is needed and documented.
2. **Defense in depth.** Combine tool settings with network controls, IAM and monitoring.
3. **No secrets in config.** Keep keys and tokens in a secrets manager or the platform's own store.
4. **Deny dangerous patterns.** Block piped execution, destructive commands, privilege escalation and credential reads.
5. **Audit everything.** Turn on logging, export it to your SIEM and review it regularly.
6. **Manage centrally.** Enforce policy through MDM, server-managed settings or an admin console.

## Contributing

Corrections, new tools and better defaults are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request. If you find a config that is weaker than it claims, follow [SECURITY.md](SECURITY.md).

## Disclaimer

These guidelines are provided for information, without warranty. Following them does not guarantee security or compliance. Vendors change settings often, so check their current documentation. The authors are not responsible for security incidents resulting from their use. This is an independent project, and product names belong to their owners.

## License

[MIT](LICENSE)
