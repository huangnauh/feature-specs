"""Exercise initializer and generated launcher behavior in isolated workspaces."""

import json
import os
from pathlib import Path
import shlex
import subprocess
import sys
import tempfile
import unittest


SKILL_ROOT = Path(__file__).resolve().parents[1]
INITIALIZER = SKILL_ROOT / "scripts" / "init_feature_specs.py"
CORE_FILES = {
    "specs/README.md",
    "specs/_template/spec.md",
    "specs/_template/design.md",
    "specs/_template/plan.md",
}
WORKSPACE_FILES = CORE_FILES | {
    "README.md",
    "AGENTS.md",
    "repositories.json",
    "specs/index.md",
    "specs/cross-repo.md",
    "scripts/start_codex.py",
}


def snapshot(root):
    return {
        str(path.relative_to(root)): path.read_bytes()
        for path in root.rglob("*")
        if path.is_file()
    }


class InitializationTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="feature-specs-test-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name)
        self.workspace = self.root / "group workspace"
        self.api = self.root / "api checkout"
        self.worker = self.root / "worker"
        self.api.mkdir()
        (self.api / ".git").mkdir()
        (self.api / "AGENTS.md").write_text("Keep this repository's existing rules.\n")
        self.worker.mkdir()
        (self.worker / ".git").write_text("gitdir: /not-used-by-this-test\n")

    def initialize(self, *arguments):
        return subprocess.run(
            [sys.executable, str(INITIALIZER), str(self.workspace), *arguments],
            capture_output=True,
            text=True,
        )

    def cross_repo_arguments(self):
        return ["--cross-repo", "--repo", "api=../api checkout", "--repo", f"worker={self.worker}"]

    def create_workspace(self):
        result = self.initialize(*self.cross_repo_arguments())
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_core_initialization_and_repeat_preserve_existing_guidance(self):
        self.workspace.mkdir()
        guidance = self.workspace / "AGENTS.md"
        guidance.write_text("Existing project guidance.\n")
        result = self.initialize()
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(snapshot(self.workspace)), CORE_FILES | {"AGENTS.md"})
        self.assertEqual(guidance.read_text(), "Existing project guidance.\n")
        before = snapshot(self.workspace)
        mtimes = {path: path.stat().st_mtime_ns for path in self.workspace.rglob("*") if path.is_file()}
        repeated = self.initialize()
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual(snapshot(self.workspace), before)
        self.assertEqual({path: path.stat().st_mtime_ns for path in mtimes}, mtimes)

    def test_core_dry_run_does_not_write(self):
        self.workspace.mkdir()
        result = self.initialize("--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(list(self.workspace.iterdir()), [])

    def test_core_missing_root_still_fails(self):
        result = self.initialize()
        self.assertNotEqual(result.returncode, 0)
        self.assertFalse(self.workspace.exists())

    def test_core_conflict_prevents_all_writes(self):
        (self.workspace / "specs").mkdir(parents=True)
        (self.workspace / "specs/README.md").write_text("Locally adapted workflow.\n")
        before = snapshot(self.workspace)
        result = self.initialize()
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(snapshot(self.workspace), before)

    def test_cross_repo_dry_run_does_not_create_workspace(self):
        result = self.initialize(*self.cross_repo_arguments(), "--dry-run")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertFalse(self.workspace.exists())

    def test_cross_repo_generates_standalone_workspace_without_modifying_members(self):
        members_before = (snapshot(self.api), snapshot(self.worker))
        self.create_workspace()
        self.assertEqual(set(snapshot(self.workspace)), WORKSPACE_FILES)
        self.assertEqual(
            json.loads((self.workspace / "repositories.json").read_text()),
            {"api": "../api checkout", "worker": "../worker"},
        )
        self.assertEqual((snapshot(self.api), snapshot(self.worker)), members_before)
        self.assertFalse((self.workspace / ".git").exists())

    def test_cross_repo_repeat_is_idempotent(self):
        self.create_workspace()
        before = snapshot(self.workspace)
        repeated = self.initialize(*self.cross_repo_arguments())
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual(snapshot(self.workspace), before)

    def test_paseo_requires_cross_repo_without_writes(self):
        result = self.initialize("--paseo")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("--paseo requires --cross-repo", result.stderr)
        self.assertFalse(self.workspace.exists())

    def test_paseo_dry_run_does_not_create_workspace(self):
        for options in [("--paseo",), ("--herdr", "--paseo")]:
            with self.subTest(options=options):
                result = self.initialize(*self.cross_repo_arguments(), *options, "--dry-run")
                self.assertEqual(result.returncode, 0, result.stderr)
                self.assertIn("PASEO.md", result.stdout)
                self.assertFalse(self.workspace.exists())

    def test_paseo_installation_without_runtime_is_idempotent_and_preserves_members(self):
        members_before = (snapshot(self.api), snapshot(self.worker))
        result = subprocess.run(
            [sys.executable, str(INITIALIZER), str(self.workspace),
             *self.cross_repo_arguments(), "--paseo"],
            capture_output=True, text=True, env=dict(os.environ, PATH=""),
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(snapshot(self.workspace)), WORKSPACE_FILES | {"PASEO.md"})
        self.assertEqual(
            (self.workspace / "PASEO.md").read_bytes(),
            (SKILL_ROOT / "assets/optional/paseo/PASEO.md").read_bytes(),
        )
        before = snapshot(self.workspace)
        repeated = self.initialize(*self.cross_repo_arguments(), "--paseo")
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual(snapshot(self.workspace), before)
        self.assertEqual((snapshot(self.api), snapshot(self.worker)), members_before)

    def test_paseo_and_herdr_can_be_installed_together(self):
        result = self.initialize(*self.cross_repo_arguments(), "--herdr", "--paseo")
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(set(snapshot(self.workspace)), WORKSPACE_FILES | {
            "PASEO.md", "HERDR.md", "herdr.json", "scripts/open_repo_tab.py",
        })
        before = snapshot(self.workspace)
        repeated = self.initialize(*self.cross_repo_arguments(), "--herdr", "--paseo")
        self.assertEqual(repeated.returncode, 0, repeated.stderr)
        self.assertEqual(snapshot(self.workspace), before)

    def test_paseo_guide_conflict_prevents_all_writes(self):
        self.workspace.mkdir()
        (self.workspace / "PASEO.md").write_text("Existing group-specific Paseo guidance.\n")
        before = snapshot(self.workspace)
        result = self.initialize(*self.cross_repo_arguments(), "--paseo")
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("PASEO.md", result.stderr)
        self.assertEqual(snapshot(self.workspace), before)

    def test_cross_repo_conflict_does_not_create_other_files(self):
        self.workspace.mkdir()
        (self.workspace / "AGENTS.md").write_text("Already owned by this project.\n")
        before = snapshot(self.workspace)
        result = self.initialize(*self.cross_repo_arguments())
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(snapshot(self.workspace), before)

    def test_file_in_parent_position_prevents_partial_initialization(self):
        self.workspace.mkdir()
        (self.workspace / "scripts").write_text("A file, not a directory.\n")
        before = snapshot(self.workspace)
        result = self.initialize(*self.cross_repo_arguments())
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(snapshot(self.workspace), before)

    def test_invalid_members_fail_before_creating_workspace(self):
        cases = [
            ["--cross-repo"],
            ["--repo", "api=../api checkout"],
            ["--cross-repo", "--repo", "api"],
            ["--cross-repo", "--repo", "=../api checkout"],
            ["--cross-repo", "--repo", "api="],
            ["--cross-repo", "--repo", "api=../missing"],
            ["--cross-repo", "--repo", "api=../api checkout", "--repo", "api=../worker"],
        ]
        for arguments in cases:
            with self.subTest(arguments=arguments):
                result = self.initialize(*arguments)
                self.assertNotEqual(result.returncode, 0)
                self.assertFalse(self.workspace.exists())

    def test_shared_member_can_belong_to_two_groups(self):
        before = snapshot(self.api)
        self.create_workspace()
        second = self.root / "another group"
        result = subprocess.run(
            [sys.executable, str(INITIALIZER), str(second), "--cross-repo", "--repo", f"api={self.api}"],
            capture_output=True,
            text=True,
        )
        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(snapshot(self.api), before)

    def test_coordination_root_cannot_also_be_a_member(self):
        before = snapshot(self.worker)
        result = subprocess.run(
            [sys.executable, str(INITIALIZER), str(self.worker), "--cross-repo", "--repo", "self=."],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertEqual(snapshot(self.worker), before)

    def test_generated_launcher_grants_manifest_members_and_preserves_arguments(self):
        self.create_workspace()
        launcher = [sys.executable, str(self.workspace / "scripts/start_codex.py")]
        preview = subprocess.run(launcher + ["--dry-run"], capture_output=True, text=True)
        self.assertEqual(preview.returncode, 0, preview.stderr)
        command = shlex.split(preview.stdout)
        self.assertEqual(command[:5], ["codex", "--cd", str(self.workspace), "--sandbox", "workspace-write"])
        self.assertEqual(command[5:], ["--add-dir", str(self.api), "--add-dir", str(self.worker)])

        bin_directory = self.root / "bin"
        bin_directory.mkdir()
        executable = bin_directory / "codex"
        executable.write_text(
            f"#!{sys.executable}\nimport json,sys\nprint(json.dumps(sys.argv[1:]))\n"
        )
        executable.chmod(0o755)
        environment = dict(os.environ, PATH=str(bin_directory) + os.pathsep + os.environ["PATH"])
        prompt = "核对方案，保留 $HOME 和 $(literal) 原文"
        actual = subprocess.run(
            launcher + ["--", "--model", "example-model", prompt],
            env=environment,
            capture_output=True,
            text=True,
        )
        self.assertEqual(actual.returncode, 0, actual.stderr)
        self.assertEqual(json.loads(actual.stdout), command[1:] + ["--model", "example-model", prompt])

    def test_generated_launcher_rejects_unavailable_member(self):
        self.create_workspace()
        (self.worker / ".git").unlink()
        result = subprocess.run(
            [sys.executable, str(self.workspace / "scripts/start_codex.py"), "--dry-run"],
            capture_output=True,
            text=True,
        )
        self.assertNotEqual(result.returncode, 0)
        self.assertIn("worker", result.stderr)

    def test_generated_launcher_rejects_invalid_manifest(self):
        self.create_workspace()
        for manifest in ["[]", "{}", "not JSON", '{"api": null}', '{"api": 3}']:
            with self.subTest(manifest=manifest):
                (self.workspace / "repositories.json").write_text(manifest)
                result = subprocess.run(
                    [sys.executable, str(self.workspace / "scripts/start_codex.py"), "--dry-run"],
                    capture_output=True,
                    text=True,
                )
                self.assertNotEqual(result.returncode, 0)
                self.assertNotIn("Traceback", result.stderr)


if __name__ == "__main__":
    unittest.main()
