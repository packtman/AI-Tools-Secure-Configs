# Changelog

Changes to configurations, guides and tooling, newest first. Use it to decide whether your own policy needs a review. This repo is a reference, so it has no releases to install.

## December 2026

### Removed

- Continue.dev configurations. The product was discontinued in June 2026.
- `allowManagedPluginsOnly` from the Claude Code files. It is not in the vendor's settings reference. Strict now uses `strictKnownMarketplaces`.
- `enable_mcp_apps` from the Codex Strict requirements, for the same reason.

### Changed

- Each tool's README opens with its status, how its tier files are used, and what was last verified.
- The main page presents the repo as a reference to read and adapt, with no install steps.
- Configs that no product loads are marked as reference checklists, in place of a placeholder schema address.
- Windsurf documentation uses the new name, Devin Desktop, and its current policy paths.
- Retired Claude and OpenAI model names are replaced.
- Gemini CLI files use `general.enableAutoUpdate`. The earlier name is not in the vendor's reference.
- Claude Code Strict blocks plugin marketplaces, sideloading flags, and skills, agents, hooks and MCP servers from user or project files.
- Codex Strict blocks plugins, unapproved marketplaces, goals and hooks that are not managed.
- Amazon Q Strict and Moderate deny actions taken on the user's behalf.

### Added

- Gemini CLI admin policy files for each tier, plus settings that block YOLO mode.
- Claude Code settings that withhold credentials from sandboxed commands and stop unanswered questions from continuing.
- A Claude Code hook that records which instruction files were loaded.
- Copilot settings that keep prompt and response content out of telemetry.
- Contributing guide, security policy, templates and automatic validation.

### Fixed

- Amazon Q IAM policies no longer contain a `_comment` element, which IAM rejects.
