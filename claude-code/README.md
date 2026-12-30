# Claude Code — Secure Admin Configuration

| At a glance | |
|---|---|
| **Status** | Active |
| **Tier files** | Vendor format (`managed-settings-*.json`). Adapt them to your own policy, then see [where it goes](#managed-settings-deployment). |
| **Last verified** | Setting names checked against the vendor reference on December 30, 2026 |
| **Roll back** | Restore the previous policy, restart the client, then confirm the change took effect. |

This directory contains comprehensive, security-hardened configurations for **Claude Code** (Anthropic's AI coding agent), targeting organization administrators who need to enforce safe tool usage, permission boundaries, sandbox isolation, MCP governance, hooks-based audit logging, and compliance policies.

## Review defaults

Baseline and Moderate start in `auto` on supported interactive clients. Managed `autoMode.classifyAllShell` suspends shell allow rules during auto mode. The sandbox remains required. Matching publication and deployment commands, WebFetch and specified MCP calls still prompt. Moderate and Strict limit sandboxed commands to managed domains. Strict starts in manual review, lets people switch to auto, and disables bypass. Review the [pilot checklist](../rollout-guide/AUTO-REVIEW.md) before upgrading.

The general managed template and Moderate rollout prompt for all remaining MCP tools. The tier examples below illustrate narrower rules for a reviewed GitHub server. Choose one policy. Combining them changes precedence.

## What Is Covered

### Core Configuration Files

| File | Purpose |
|------|---------|
| `managed-settings.json` | Enterprise managed settings — deploy via MDM, admin console, or filesystem |
| `settings.json` | Recommended project-level settings (commit to `.claude/settings.json`) |
| `CLAUDE.md` | Secure project instructions template (commit to repo root or `.claude/`) |

### Example Configurations

| File | Purpose |
|------|---------|
| `examples/managed-settings-strict.json` | **Strict** — Maximum-restriction lockdown (regulated environments) |
| `examples/managed-settings-moderate.json` | **Moderate** — Balanced enterprise policy (standard dev teams) |
| `examples/managed-settings-baseline.json` | **Baseline** — Essential security only (startups, individual devs) |
| `examples/managed-settings-drop-in.md` | Multi-file drop-in directory guide |
| `examples/hooks-security.json` | Security-focused hooks (audit, secret scanning, destructive command blocking) |
| `examples/hook-scripts/*.sh` | Example hook shell scripts to review and adapt |
| `examples/sandbox-config.json` | OS-level sandbox (filesystem + network isolation) |
| `examples/managed-mcp.json` | Managed MCP server configuration |
| `examples/mcp-security.md` | MCP server security guide (risk model, allowlists, best practices) |
| `examples/mcp-tool-permissions.json` | Example: allow, ask, or deny specific MCP tool calls |
| `examples/server-managed-settings-guide.md` | Claude.ai Admin Console deployment guide |
| `examples/environment-variables-reference.md` | Security-relevant env vars reference |
| `examples/permissions-cheatsheet.md` | Complete permission rules quick reference |

---

## Settings Hierarchy (highest → lowest priority)

1. **Managed** — `managed-settings.json`, MDM policies, or server-managed (cannot be overridden)
2. **Command line** — Temporary session overrides (`--model`, `--allowedTools`)
3. **Local** — `.claude/settings.local.json` (git-ignored, personal)
4. **Project** — `.claude/settings.json` (committed, team-shared)
5. **User** — `~/.claude/settings.json` (personal defaults)

If a tool is denied at any level, no other level can allow it.

---

## Managed Settings Deployment

### File-based (MDM or manual)

| OS | File path |
|----|-----------|
| macOS | `/Library/Application Support/ClaudeCode/managed-settings.json` |
| Linux / WSL | `/etc/claude-code/managed-settings.json` |
| Windows | `C:\Program Files\ClaudeCode\managed-settings.json` |

Supports a `managed-settings.d/` drop-in directory alongside the base file for modular policy deployment.

### MDM / OS-level policies

| Platform | Mechanism |
|----------|-----------|
| macOS | Managed preferences domain `com.anthropic.claudecode` (deploy via Jamf, Kandji, etc.) |
| Windows (machine) | Registry `HKLM\SOFTWARE\Policies\ClaudeCode` → `Settings` value (REG_SZ containing JSON) |
| Windows (user) | Registry `HKCU\SOFTWARE\Policies\ClaudeCode` (lowest policy priority) |

### Server-managed (Admin Console)

- Configure in **Claude.ai → Admin Settings → Claude Code → Managed settings**.
- Requires Claude for Teams or Enterprise, Claude Code ≥ 2.1.38.
- No MDM infrastructure needed.
- See `examples/server-managed-settings-guide.md` for details.

---

## Permission Rules

### Evaluation order

```
deny  →  ask  →  allow
```

The first matching rule wins. Deny rules always take precedence.

### Rule types

| Rule | Effect |
|------|--------|
| `deny` | Blocks the tool entirely |
| `ask` | Prompts user for approval each time |
| `allow` | Runs without confirmation |

### Key syntax

| Pattern | Matches |
|---------|---------|
| `Bash(curl * \| bash)` | Piped execution |
| `Bash(sudo *)` | Privilege escalation |
| `Read(./.env)` | Reading .env files |
| `Read(~/.ssh/**)` | Reading SSH keys |
| `Read(//etc/shadow)` | Absolute path to system files |
| `Write(~/.bashrc)` | Writing to shell config |
| `mcp__servername__*` | All tools from an MCP server |
| `Agent(Explore)` | Explore subagent |

See `examples/permissions-cheatsheet.md` for the complete reference.

---

## Sandbox (OS-Level Isolation)

Claude Code's sandbox provides OS-level filesystem and network isolation for Bash commands:

- **macOS:** Uses Seatbelt framework
- **Linux / WSL2:** Uses bubblewrap

### Key sandbox settings

| Setting | Description |
|---------|-------------|
| `sandbox.enabled` | Enable/disable sandbox |
| `sandbox.autoAllowBashIfSandboxed` | Auto-approve sandboxed Bash (no per-command prompts) |
| `sandbox.allowUnsandboxedCommands` | Allow escape hatch to run outside sandbox |
| `sandbox.failIfUnavailable` | Fail hard if sandbox cannot start |
| `sandbox.filesystem.allowWrite` | Paths writable by sandboxed processes |
| `sandbox.filesystem.denyRead` | Paths blocked from reading |
| `sandbox.network.allowedDomains` | Domains accessible from sandbox |
| `sandbox.network.deniedDomains` | Domains always blocked |
| `sandbox.network.allowManagedDomainsOnly` | Only managed-level domain allowlist applies |

See `examples/sandbox-config.json` for a complete example.

---

## Hooks (Lifecycle Automation)

Hooks execute at specific points in Claude Code's lifecycle. Security-relevant hooks:

| Event | Use case |
|-------|----------|
| `PreToolUse` | Block dangerous commands, validate MCP inputs |
| `PostToolUse` | Scan for leaked secrets, audit log commands |
| `Stop` | Session-end audit summary |
| `ConfigChange` | Log configuration modifications |

Hook types: `command` (shell), `http` (webhook), `mcp_tool`, `prompt` (LLM), `agent`.

See `examples/hooks-security.json` and `examples/hook-scripts/` for examples.

### Managed hooks control

| Setting | Effect |
|---------|--------|
| `allowManagedHooksOnly` | Block all user/project/plugin hooks |
| `allowedHttpHookUrls` | Allowlist for HTTP hook target URLs |
| `httpHookAllowedEnvVars` | Allowlist for env vars in HTTP hook headers |
| `disableAllHooks` | Kill switch for all hooks |

---

## MCP Server Governance

| Setting | Effect |
|---------|--------|
| `allowedMcpServers` | Allowlist of permitted MCP servers |
| `deniedMcpServers` | Blocklist of prohibited MCP servers |
| `allowManagedMcpServersOnly` | Only managed allowlist applies |
| `disableClaudeAiConnectors` | Stop fetching MCP connectors from the signed-in claude.ai account. Pin `true` on Moderate and Strict. Distinct from `allowAllClaudeAiMcps` (leave unset). |
| `enableAllProjectMcpServers` | Auto-approve project `.mcp.json` servers |
| `enabledMcpjsonServers` | Pre-approve specific project servers |
| `disabledMcpjsonServers` | Block specific project servers |
| `env.CLAUDE_CODE_MCP_ALLOWLIST_ENV` | Prevent stdio servers from inheriting undeclared shell credentials |

Deploy `managed-mcp.json` alongside `managed-settings.json` for organization-wide MCP servers.

The [Strict](./examples/managed-settings-strict.json), [Moderate](./examples/managed-settings-moderate.json), and [Baseline](./examples/managed-settings-baseline.json) managed configuration examples **already include tier-appropriate MCP tool-call rules**. Strict denies all MCP tools; Moderate allows narrow metadata searches, asks before content reads and mutations; Baseline allows approved reads, asks before mutations. Both Moderate and Baseline deny destructive GitHub calls and filesystem/shell MCP tools. See the [tier comparison and verification steps](./examples/mcp-security.md#tiered-managed-configuration-examples) or reuse the [standalone permission snippet](./examples/mcp-tool-permissions.json) with care.

See `examples/mcp-security.md` for the complete security guide.

---

## Model selection

`ANTHROPIC_MODEL`, `CLAUDE_MODEL`, `--model`, and `/model` override the session model. They are not an organization allowlist. Do not pin those variables in managed `env`.

| Setting | Effect |
|---------|--------|
| `availableModels` | Allowlist of families or IDs for the main session, subagents, skills, advisor, and background agents. A managed list replaces user and project entries as of v2.1.175. Do not ship `[]` expecting total lockdown: Default still works. |
| `enforceAvailableModels` | Extend the allowlist to the Default picker option. Requires Claude Code v2.1.175+ and a non-empty `availableModels` list. |

Cloud sessions on Anthropic-managed VMs ignore device files. Deliver the list through server-managed settings. Claude Enterprise console model restrictions (v2.1.187+) apply in addition to this list; Console API-key orgs have no console control and must use these keys.

---

## Background Task Governance

Claude Code 2.1.212 and later automatically moves a main-conversation MCP call to the background after two minutes. The call remains subject to its wall-clock and idle timeouts, but Claude can begin other work before it settles.

| Tier | Managed `env` control | Workflow effect |
|------|-----------------------|-----------------|
| Baseline | None | Vendor default, including automatic MCP backgrounding |
| Moderate | `CLAUDE_CODE_MCP_AUTO_BACKGROUND_MS: "0"` | No implicit MCP backgrounding; the additional background-task lock also disables Ctrl+B |
| Strict | `CLAUDE_CODE_DISABLE_BACKGROUND_TASKS: "1"` | No automatic or explicit Bash, subagent, or MCP background tasks |

Moderate and Strict use `requiredMinimumVersion: "2.1.345"` so clients that do not understand the new MCP control cannot start. Baseline retains the softer `minimumVersion` updater floor. See `examples/settings-rationale.md` and `examples/environment-variables-reference.md` for threat, rollback, and gateway compatibility guidance.

---

## Managed-Only Settings (Cannot Be Overridden)

| Setting | Effect |
|---------|--------|
| `allowManagedPermissionRulesOnly` | Block user/project permission rules |
| `allowManagedHooksOnly` | Block user/project hooks |
| `allowManagedMcpServersOnly` | Only managed MCP allowlist |
| `forceRemoteSettingsRefresh` | Fail-closed startup |
| `channelsEnabled` | Enable/disable channels |
| `fastMode` | Enable/disable Claude Code Fast mode (research-preview high-cost Opus speed path) |
| `blockedMarketplaces` | Block plugin marketplace sources |
| `strictKnownMarketplaces` | Restrict marketplace sources |
| `sandbox.filesystem.allowManagedReadPathsOnly` | Only managed read paths |
| `sandbox.network.allowManagedDomainsOnly` | Only managed domains |

---

## Deployment Checklist

### Phase 1: Identity & Access
- [ ] Set `forceLoginMethod: "claudeai"` to restrict to org accounts.
- [ ] Set `forceLoginOrgUUID` to lock to your organization.
- [ ] Set `requiredMinimumVersion` for a startup-blocking enterprise floor; `minimumVersion` only prevents updater downgrades.
- [ ] Pin `availableModels` plus `enforceAvailableModels: true` so `--model`, `ANTHROPIC_MODEL`, and Default cannot pick an unapproved family. Do not set `ANTHROPIC_MODEL` in managed `env` as a substitute.
- [ ] Set `autoUpdatesChannel: "stable"` for controlled updates.

### Phase 2: Permissions
- [ ] Deploy `managed-settings.json` with deny rules for dangerous patterns.
- [ ] Set `disableBypassPermissionsMode: "disable"`.
- [ ] Verify `/permissions`, `/status` and `claude auto-mode config`. Leave `disableAutoMode` unset in every tier.
- [ ] Set `disableWorkflows: true` until dynamic workflows have a pilot and usage monitoring.
- [ ] Set `fastMode: false` and `CLAUDE_CODE_DISABLE_FAST_MODE=1` until Fast mode has billing, usage-credit, and an exception process. This is not Codex `features.fast_mode`; pin both if the org runs both tools.
- [ ] Consider `allowManagedPermissionRulesOnly: true` for maximum control.

### Phase 3: Sandbox
- [ ] Enable sandbox with `sandbox.enabled: true`.
- [ ] Configure `filesystem.denyRead` for sensitive paths.
- [ ] Configure `filesystem.denyWrite` to restrict writes.
- [ ] Configure `network.allowedDomains` for approved registries and set `network.allowManagedDomainsOnly: true` for Moderate and Strict.
- [ ] Set `allowUnsandboxedCommands: false`.

### Phase 4: MCP Governance
- [ ] Define `allowedMcpServers` and `deniedMcpServers`.
- [ ] Deploy `managed-mcp.json` for org-wide MCP servers.
- [ ] Set `disableClaudeAiConnectors: true` on Moderate and Strict so claude.ai account connectors do not load.
- [ ] Leave `allowAllClaudeAiMcps` unset (default `false`) unless you intentionally load claude.ai connectors beside `managed-mcp.json`.
- [ ] Consider `allowManagedMcpServersOnly: true` for strict environments.
- [ ] Set `CLAUDE_CODE_MCP_ALLOWLIST_ENV: "1"` and declare each server's required environment explicitly.
- [ ] Set the tier-appropriate background task control and test a long MCP call on Claude Code 2.1.345 or later.

### Phase 5: Hooks & Monitoring
- [ ] Deploy audit logging hooks (PostToolUse).
- [ ] Deploy secret-scanning hooks (PostToolUse for Write|Edit).
- [ ] Deploy destructive command blocking hooks (PreToolUse for Bash).
- [ ] Set `allowedHttpHookUrls` to restrict hook destinations.
- [ ] Consider `allowManagedHooksOnly: true` for strict environments.

### Phase 6: Project-Level
- [ ] Commit `.claude/settings.json` to all repositories.
- [ ] Commit `CLAUDE.md` or `.claude/CLAUDE.md` to all repositories.
- [ ] Review and update deny rules quarterly.
