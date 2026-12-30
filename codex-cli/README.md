# OpenAI Codex CLI — Secure Admin Configuration

| At a glance | |
|---|---|
| **Status** | Active |
| **Tier files** | Vendor format (`config-*.toml`). Adapt them to your own policy, then see [where it goes](#configuration-hierarchy-highest--lowest-priority). |
| **Last verified** | Models checked on December 30, 2026 |
| **Roll back** | Restore the previous policy, restart the client, then confirm the change took effect. |

This directory contains security-hardened configurations for **OpenAI Codex CLI** (the AI coding agent), targeting administrators who need to enforce sandbox restrictions, approval policies, and credential management.

## What Is Covered

| File | Purpose |
|------|---------|
| `config.toml` | Secure user-level configuration (`~/.codex/config.toml`) |
| `project-config.toml` | Secure project-level configuration (`.codex/config.toml`) |
| `examples/config-strict.toml` | **Strict** — Maximum-restriction configuration |
| `examples/config-moderate.toml` | **Moderate** — Balanced development configuration |
| `examples/config-baseline.toml` | **Baseline** — Essential security only (startups, individual devs) |
| `examples/system-config.toml` | System-wide defaults (`/etc/codex/config.toml`) |

## Configuration Hierarchy (highest → lowest priority)

1. **Command-line arguments** — Override defaults within managed constraints
2. **Project config** — `.codex/config.toml` (loaded only for trusted projects)
3. **User config** — `~/.codex/config.toml`
4. **System config** — `/etc/codex/config.toml` (Unix only)

## Key Security Concepts

### Sandbox Modes

| Mode | File access | Network | Use case |
|------|------------|---------|----------|
| `read-only` | Read-only workspace | Disabled | Code review, analysis |
| `workspace-write` | Read/write workspace | Disabled | Local development (default) |
| `danger-full-access` | Full system access | Enabled | NOT recommended for production |

**Security rule:** Never use `danger-full-access` in production or shared environments.

### Approval policies

`approval_policy = "on-request"` controls when a request can be raised. `approvals_reviewer` routes eligible requests. Actions already permitted in the sandbox may run without review. The `never` policy prevents escalation requests.

| Tier | Reviewer default | Sandbox | Managed reviewer options |
|---|---|---|---|
| Baseline and Moderate | `auto_review` | Workspace write, sandbox network off | Automatic or user |
| Strict | `user` | Read only | User only |

Deploy the matching [requirements file](../codex-desktop/examples/requirements-moderate.toml) to constrain overrides. Both clients share these files. See [review scope, exceptions and rollback](../rollout-guide/AUTO-REVIEW.md).

### Protected Paths

The `.codex/` directory and `.git/` are always protected, even in writable sandbox modes.

### Credential Storage

| Option | Location | Security |
|--------|----------|----------|
| `keyring` | OS credential store | Most secure — uses macOS Keychain, Windows Credential Manager, or Linux Secret Service |
| `file` | `~/.codex/auth.json` | Less secure — plaintext file |
| `auto` | Keyring with file fallback | Recommended default |

## Deployment Checklist

1. Deploy `/etc/codex/config.toml` on all developer machines for organization-wide defaults.
2. Set `sandbox_mode = "workspace-write"` as the maximum allowed mode.
3. Set `approval_policy = "on-request"` for strict environments.
4. Configure `cli_auth_credentials_store = "keyring"` to avoid plaintext credential files.
5. Disable network access unless explicitly required.
6. Audit `.codex/config.toml` in project repositories before marking them as trusted.
