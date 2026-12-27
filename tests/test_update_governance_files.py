import contextlib
import importlib.util
import io
import os
import shutil
import sys
import tempfile
import types
import unittest
from pathlib import Path
from unittest import mock

SCRIPT_PATH = (
    Path(__file__).resolve().parents[1]
    / "scripts"
    / "update-governance-files-in-repos.py"
)


class FakeGithubException(Exception):
    pass


def load_script():
    github_module = types.ModuleType("github")
    github_module.__path__ = []
    github_module.Github = object
    exception_module = types.ModuleType("github.GithubException")
    exception_module.GithubException = FakeGithubException
    github_module.GithubException = exception_module

    previous = {
        name: sys.modules.get(name)
        for name in ("github", "github.GithubException")
    }
    sys.modules["github"] = github_module
    sys.modules["github.GithubException"] = exception_module
    try:
        spec = importlib.util.spec_from_file_location(
            "update_governance_files_in_repos", SCRIPT_PATH
        )
        module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(module)
        return module
    finally:
        for name, old_module in previous.items():
            if old_module is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = old_module


script = load_script()


class FakeCommit:
    sha = "base-sha"


class FakeBranch:
    commit = FakeCommit()


class FakeContentsFile:
    sha = "existing-sha"


class FakePullRequest:
    def __init__(self, number, html_url):
        self.number = number
        self.html_url = html_url


class FakeRepo:
    def __init__(self, name):
        self.name = name
        self.default_branch = "main"
        self.fail_files = set()
        self.create_git_ref_error = None
        self.create_pull_error = None
        self.created_refs = []
        self.pull_requests = []

    def get_branch(self, branch_name):
        return FakeBranch()

    def create_git_ref(self, ref, sha):
        if self.create_git_ref_error is not None:
            raise self.create_git_ref_error
        self.created_refs.append((ref, sha))

    def get_contents(self, filename, ref=None):
        return FakeContentsFile()

    def update_file(self, filename, message, content, sha, branch=None):
        if filename in self.fail_files:
            raise RuntimeError(f"update failed for {filename}")

    def create_file(self, filename, message, content, branch=None):
        if filename in self.fail_files:
            raise RuntimeError(f"create failed for {filename}")

    def create_pull(self, title, body, base, head):
        if self.create_pull_error is not None:
            raise self.create_pull_error
        pr = FakePullRequest(
            len(self.pull_requests) + 1,
            f"https://github.com/kubescape/{self.name}/pull/{len(self.pull_requests) + 1}",
        )
        self.pull_requests.append(pr)
        return pr


class FakeUser:
    name = "Test User"
    login = "tester"
    id = 123


class FakeOrganization:
    def __init__(self, repos):
        self.repos = repos

    def get_repo(self, repo_name):
        return self.repos[repo_name]


class FakeGithubClient:
    def __init__(self, repos):
        self.repos = repos

    def get_user(self):
        return FakeUser()

    def get_organization(self, org_name):
        return FakeOrganization(self.repos)


class UpdateGovernanceFilesTests(unittest.TestCase):
    def make_local_files(self, *names):
        directory = tempfile.mkdtemp()
        self.addCleanup(shutil.rmtree, directory)
        paths = {}
        for name in names:
            path = os.path.join(directory, name)
            with open(path, "w", encoding="utf-8") as f:
                f.write("updated content")
            paths[name] = path
        missing_path = os.path.join(directory, "missing", "SECURITY.md")
        return paths, missing_path

    def run_update(self, repos, governance_files):
        with mock.patch.object(
            script, "Github", return_value=FakeGithubClient(repos)
        ):
            with contextlib.redirect_stdout(io.StringIO()):
                return script.update_governance_files(
                    "kubescape",
                    "test-token",
                    governance_files,
                    list(repos),
                )

    def test_first_repo_file_failure_skips_pr_without_crashing(self):
        first = FakeRepo("first")
        second = FakeRepo("second")
        first.fail_files.add("SECURITY.md")
        paths, _ = self.make_local_files("SECURITY.md")

        pr_urls, failed_repos = self.run_update(
            {"first": first, "second": second},
            {"SECURITY.md": paths["SECURITY.md"]},
        )

        self.assertEqual(pr_urls, ["https://github.com/kubescape/second/pull/1"])
        self.assertEqual(failed_repos, ["first"])
        self.assertEqual(first.pull_requests, [])
        self.assertEqual(len(second.pull_requests), 1)

    def test_later_repo_file_failure_does_not_append_stale_pr(self):
        first = FakeRepo("first")
        second = FakeRepo("second")
        second.fail_files.add("SECURITY.md")
        paths, _ = self.make_local_files("SECURITY.md")

        pr_urls, failed_repos = self.run_update(
            {"first": first, "second": second},
            {"SECURITY.md": paths["SECURITY.md"]},
        )

        self.assertEqual(pr_urls, ["https://github.com/kubescape/first/pull/1"])
        self.assertEqual(failed_repos, ["second"])
        self.assertEqual(len(first.pull_requests), 1)
        self.assertEqual(second.pull_requests, [])

    def test_github_exception_on_create_pull_records_failed_repo(self):
        repo = FakeRepo("restricted")
        repo.create_pull_error = FakeGithubException(
            "Resource not accessible by integration"
        )
        paths, _ = self.make_local_files("SECURITY.md")

        pr_urls, failed_repos = self.run_update(
            {"restricted": repo},
            {"SECURITY.md": paths["SECURITY.md"]},
        )

        self.assertEqual(pr_urls, [])
        self.assertEqual(failed_repos, ["restricted"])

    def test_github_exception_on_create_git_ref_records_failed_repo(self):
        repo = FakeRepo("no-write-access")
        repo.create_git_ref_error = FakeGithubException(
            "Resource not accessible by integration"
        )
        paths, _ = self.make_local_files("SECURITY.md")

        pr_urls, failed_repos = self.run_update(
            {"no-write-access": repo},
            {"SECURITY.md": paths["SECURITY.md"]},
        )

        self.assertEqual(pr_urls, [])
        self.assertEqual(failed_repos, ["no-write-access"])
        self.assertEqual(repo.pull_requests, [])

    def test_multiple_file_failures_record_repo_once(self):
        repo = FakeRepo("multiple-failures")
        repo.fail_files.add("ADOPTERS.md")
        paths, missing_path = self.make_local_files("ADOPTERS.md")

        pr_urls, failed_repos = self.run_update(
            {"multiple-failures": repo},
            {
                "ADOPTERS.md": paths["ADOPTERS.md"],
                "SECURITY.md": missing_path,
            },
        )

        self.assertEqual(pr_urls, [])
        self.assertEqual(failed_repos, ["multiple-failures"])
        self.assertEqual(repo.pull_requests, [])


if __name__ == "__main__":
    unittest.main()
