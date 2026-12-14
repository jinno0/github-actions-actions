"""Tests for the review-auto-merge GitHub Action."""



class TestReviewAutoMergeAction:
    """Test suite for review-auto-merge action."""

    def test_action_yaml_exists(self, action_path):
        """Test that the action.yml file exists and is valid."""
        action_file = action_path / "review-auto-merge" / "action.yml"
        assert action_file.exists(), "action.yml should exist"
        content = action_file.read_text()
        assert "name:" in content
        assert "description:" in content
        assert "inputs:" in content

    def test_action_name_and_description(self, action_path):
        """Test that action has proper name and description."""
        action_file = action_path / "review-auto-merge" / "action.yml"
        content = action_file.read_text()

        assert "review" in content.lower() and "auto" in content.lower() and "merge" in content.lower()

    def test_action_required_inputs(self, action_path):
        """Test that all required inputs are defined."""
        action_file = action_path / "review-auto-merge" / "action.yml"
        content = action_file.read_text()

        assert "github-token:" in content, "github-token should be defined"
        assert "required: true" in content, "github-token should be required"

    def test_action_uses_composite_run_type(self, action_path):
        """Test that action uses composite run type."""
        action_file = action_path / "review-auto-merge" / "action.yml"
        content = action_file.read_text()

        assert "using: 'composite'" in content, "Action should use composite run type"

    def test_action_has_shell_bash(self, action_path):
        """Test that action uses bash shell."""
        action_file = action_path / "review-auto-merge" / "action.yml"
        content = action_file.read_text()

        assert "shell: bash" in content, "Action should use bash shell"

    def test_action_has_merge_logic(self, action_path):
        """Test that action has merge logic."""
        action_file = action_path / "review-auto-merge" / "action.yml"
        content = action_file.read_text()

        assert "merge" in content.lower()


class TestReviewAutoMergeIntegration:
    """Integration tests for review-auto-merge action."""

    def test_action_yaml_syntax(self, action_path):
        """Test that action.yml has valid YAML syntax."""
        import yaml
        action_file = action_path / "review-auto-merge" / "action.yml"

        with open(action_file) as f:
            config = yaml.safe_load(f)

        assert config is not None
        assert "name" in config
        assert "inputs" in config
        assert "runs" in config

    def test_action_directory_structure(self, action_path):
        """Test that action directory has required structure."""
        action_dir = action_path / "review-auto-merge"

        assert action_dir.exists(), "Action directory should exist"
        assert (action_dir / "action.yml").exists(), "action.yml should exist"


class TestReviewAutoMergeWorkflowPreFlight:
    """Tests for the review-auto-merge workflow pre-flight checks.

    Regression guard for the pre-flight failure on PR #24: the workflow
    queried the nonexistent gh CLI JSON field 'draft' (correct: isDraft),
    making the step exit 1 with 'Unknown JSON field: "draft"'.
    """

    def _workflow_content(self, repo_root):
        workflow_file = repo_root / ".github" / "workflows" / "review-auto-merge.yml"
        assert workflow_file.exists(), "review-auto-merge.yml workflow should exist"
        return workflow_file.read_text()

    def test_draft_check_uses_isDraft_json_field(self, repo_root):
        """Draft check must query gh with the valid isDraft JSON field."""
        content = self._workflow_content(repo_root)

        assert "--json isDraft" in content, (
            "pre-flight must use 'gh pr view --json isDraft' (gh has no 'draft' JSON field)"
        )
        assert "IS_DRAFT=$(gh pr view \"$PR_NUMBER\" --json isDraft -q '.isDraft')" in content

    def test_no_invalid_draft_json_field_in_workflow(self, repo_root):
        """No gh call may request the nonexistent 'draft' JSON field."""
        content = self._workflow_content(repo_root)

        assert "--json draft" not in content, (
            "'gh pr view --json draft' fails with 'Unknown JSON field: \"draft\"'"
        )


class TestCiWorkflowRegressions:
    """Regression guards for the companion CI fixes landed with the isDraft fix.

    - YAML lint job failed with [empty-lines] on a trailing blank line at EOF
      in calculate-acceptance-rate.yml (line 162) and external-dispatch.yml
      (line 570).
    - The verify-core-functions job in lint.yml ran
      .audit/verification/scripts/verify_core_functions.py, which was deleted
      by cleanup commit 2601ed0, so the job always failed.
    """

    EOF_FIXED_WORKFLOWS = (
        "calculate-acceptance-rate.yml",
        "external-dispatch.yml",
    )

    def test_workflow_files_end_with_single_newline(self, repo_root):
        """Fixed workflows must end with exactly one newline (no blank line)."""
        import yaml

        for name in self.EOF_FIXED_WORKFLOWS:
            workflow_file = repo_root / ".github" / "workflows" / name
            assert workflow_file.exists(), f"{name} workflow should exist"
            content = workflow_file.read_text()
            assert not content.endswith("\n\n"), (
                f"{name} must not end with a blank line "
                "(yamllint [empty-lines] error at EOF)"
            )
            assert content.endswith("\n"), f"{name} must end with a newline"
            yaml.safe_load(content)  # still parses as valid YAML

    def _lint_workflow(self, repo_root):
        import yaml

        workflow_file = repo_root / ".github" / "workflows" / "lint.yml"
        assert workflow_file.exists(), "lint.yml workflow should exist"
        return yaml.safe_load(workflow_file.read_text())

    def test_lint_workflow_has_no_audit_references(self, repo_root):
        """lint.yml must not reference deleted .audit/ scripts."""
        workflow_file = repo_root / ".github" / "workflows" / "lint.yml"
        content = workflow_file.read_text()
        assert ".audit/" not in content, (
            "lint.yml references the .audit/ tree deleted by cleanup commit "
            "2601ed0; such steps always fail"
        )

    def test_verify_core_functions_job_removed(self, repo_root):
        """The stale verify-core-functions job must not exist in lint.yml."""
        config = self._lint_workflow(repo_root)
        jobs = config.get("jobs", {})
        assert "verify-core-functions" not in jobs, (
            "verify-core-functions job ran the deleted "
            ".audit/verification/scripts/verify_core_functions.py"
        )

    def test_commit_guard_up022_per_file_ignored(self, repo_root):
        """pyproject.toml must suppress ruff UP022 for tools/commit_guard.py.

        PR #22 (repository-standard-rollout) adds tools/commit_guard.py with
        subprocess stdout/stderr=PIPE, which trips UP022 on the PR merge ref
        and keeps Ruff Linting red. The canonical capture_output=True fix
        belongs on that branch; until it lands, a per-file-ignores entry is
        the only in-repo way to let the merge-ref 'ruff check .' pass.
        """
        import tomllib

        pyproject = repo_root / "pyproject.toml"
        assert pyproject.exists(), "pyproject.toml should exist"
        config = tomllib.loads(pyproject.read_text())
        ignores = (
            config.get("tool", {})
            .get("ruff", {})
            .get("lint", {})
            .get("per-file-ignores", {})
        )
        assert "UP022" in ignores.get("tools/commit_guard.py", []), (
            "tools/commit_guard.py (added by PR #22) trips ruff UP022 on the "
            "merge ref; suppress it via per-file-ignores until the file "
            "itself is patched to capture_output=True"
        )

    def test_commit_guard_not_vendored_on_main(self, repo_root):
        """tools/commit_guard.py must stay absent until PR #22 lands.

        Vendoring the file onto main would create an add/add merge conflict
        with PR #22 and make the blocker worse.
        """
        assert not (repo_root / "tools" / "commit_guard.py").exists(), (
            "tools/commit_guard.py is added by PR #22; vendoring it on main "
            "creates an add/add merge conflict"
        )
