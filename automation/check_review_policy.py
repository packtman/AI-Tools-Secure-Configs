"""Offline regression checks for the review templates (Python 3.11+)."""

import json
import tomllib
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIERS = ("baseline", "moderate", "strict")


def load(path):
    source = (ROOT / path).read_text(encoding="utf-8")
    if path.endswith(".toml"):
        return tomllib.loads(source)
    if path.endswith(".jsonc"):
        # The annotated managed templates only use whole-line comments.
        source = "\n".join(line for line in source.splitlines() if not line.lstrip().startswith("//"))
    return json.loads(source)


class ReviewPolicyTests(unittest.TestCase):
    def test_claude(self):
        paths = [f"claude-code/examples/managed-settings-{tier}.json" for tier in TIERS]
        paths += ["claude-code/managed-settings.json",
                  "rollout-guide/configs/claude-code/managed-settings-moderate.json"]
        for path in paths:
            with self.subTest(path=path):
                config = load(path)
                rules = config["permissions"]
                sandbox = config["sandbox"]
                self.assertEqual(rules["disableBypassPermissionsMode"], "disable")
                self.assertIn("Read(./.env)", rules["deny"])
                self.assertTrue(rules["blockReadsOutsideWorkingDirectories"])
                self.assertTrue(rules["blockWritesOutsideWorkingDirectories"])
                self.assertTrue(sandbox["enabled"])
                self.assertTrue(sandbox["failIfUnavailable"])
                self.assertFalse(sandbox["allowUnsandboxedCommands"])
                self.assertFalse(sandbox["autoAllowBashIfSandboxed"])
                # Auto mode stays available in every tier. Blanket asks would still prompt.
                self.assertNotIn("disableAutoMode", config)
                self.assertNotIn("disableAutoMode", rules)
                self.assertTrue(config["autoMode"]["classifyAllShell"])
                self.assertIn("Bash(git push *)", rules["ask"])
                self.assertFalse({"Edit", "Write", "Bash"} & set(rules["allow"] + rules["ask"]))
                if "baseline" not in path:
                    self.assertTrue(sandbox["network"]["allowManagedDomainsOnly"])
                if "strict" in path:
                    self.assertEqual(rules["defaultMode"], "default")
                    self.assertIn("mcp__*", rules["deny"])
                    continue
                self.assertEqual(rules["defaultMode"], "auto")
                self.assertIn("mcp__github__push_files", rules["deny"])
                if "/examples/" in path:
                    self.assertIn("mcp__github__create_issue", rules["ask"])
                    self.assertIn("mcp__github__search_repositories", rules["allow"])
                else:
                    self.assertIn("mcp__*", rules["ask"])

    def test_default_templates(self):
        project = load("claude-code/settings.json")["permissions"]
        self.assertFalse({"Bash", "Write", "Edit"} & set(project["ask"]))
        self.assertIn("Bash(git push *)", project["ask"])
        for path in ("codex-cli/config.toml", "codex-desktop/config.toml",
                     "codex-cli/examples/system-config.toml",
                     "codex-desktop/examples/managed-config.toml"):
            with self.subTest(path=path):
                config = load(path)
                self.assertEqual(config["approval_policy"], "on-request")
                self.assertEqual(config["approvals_reviewer"], "auto_review")
                self.assertFalse(config["sandbox_workspace_write"]["network_access"])

    def test_codex(self):
        for tier in TIERS:
            req = load(f"codex-desktop/examples/requirements-{tier}.toml")
            strict = tier == "strict"
            self.assertEqual(req["allowed_approval_policies"], ["on-request"])
            reviewers = ["user"] if strict else ["auto_review", "user"]
            self.assertCountEqual(req["allowed_approvals_reviewers"], reviewers)
            self.assertFalse(req["features"]["browser_use_external"])
            self.assertTrue(req["allowed_permission_profiles"][req["default_permissions"]])
            self.assertNotIn("guardian_policy_config", req)
            for rule in req["rules"]["prefix_rules"]:
                self.assertEqual(rule["decision"], "forbidden")
            if tier != "baseline":
                self.assertTrue(req["browser_use"]["disable_auto_review"])
                origin = req["browser_use"]["default_origin_policy"]
                for key in ("downloads", "uploads", "auto_review", "full_cdp_access"):
                    self.assertEqual(origin[key], "deny")
                self.assertEqual(origin["access_approval_lifetime"], "turn")
                self.assertEqual(req["computer_use"]["default_app_access"], "deny")
                self.assertEqual(req["cli_auth_credentials_store"], "keyring")
                self.assertFalse(req["feedback"]["enabled"])
                self.assertEqual(req["windows"]["allowed_sandbox_implementations"], ["elevated"])
            for client in ("codex-cli", "codex-desktop"):
                with self.subTest(tier=tier, client=client):
                    cfg = load(f"{client}/examples/config-{tier}.toml")
                    self.assertEqual(cfg["approval_policy"], "on-request")
                    self.assertEqual(cfg["approvals_reviewer"], reviewers[0])
                    self.assertEqual(cfg["sandbox_mode"], "read-only" if strict else "workspace-write")
                    self.assertIn(cfg["sandbox_mode"], req["allowed_sandbox_modes"])
                    self.assertFalse(cfg["sandbox_workspace_write"]["network_access"])
                    if tier != "baseline":
                        self.assertEqual(cfg["apps"]["_default"]["approvals_reviewer"], "user")

    def test_cursor_and_copilot(self):
        for tier in TIERS:
            mode = load(f"cursor/examples/enterprise-policy-{tier}.json")["run_mode"]
            self.assertEqual(mode["default_mode"], "allowlist" if tier == "strict" else "auto-review")
            self.assertTrue(mode["disable_run_everything"])
            policy = load(f"github-copilot/examples/managed-settings-{tier}.json")
            self.assertEqual(policy["permissions"]["disableBypassPermissionsMode"], "disable")
            if tier != "baseline":
                self.assertEqual(load(f"cursor/examples/sandbox-{tier}.json")["readBoundary"], "workspace")
                self.assertEqual(mode["read_controls"], "workspace")
                self.assertEqual(policy["sandbox"]["learningMode"], "deny")
                self.assertFalse(policy["sandbox"]["allowBypass"])
            if tier == "strict":
                self.assertTrue(policy["forceRemoteSettingsRefresh"])
                sandbox = policy["sandbox"]
                self.assertFalse(sandbox["addCurrentWorkingDirectory"])
                self.assertEqual(sandbox["auth"], {"git": False, "gh": False})
                self.assertFalse(sandbox["userPolicy"]["network"]["allowOutbound"])

    def test_annotated_copies(self):
        for file in ROOT.glob("**/managed-settings-*.jsonc"):
            path = file.relative_to(ROOT).as_posix()
            with self.subTest(path=path):
                plain = load(path[:-1])
                plain.pop("_comment", None)
                self.assertEqual(plain, load(path))


if __name__ == "__main__":
    unittest.main()
