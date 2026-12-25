import contextlib
import importlib.util
import io
import unittest
from pathlib import Path
from unittest.mock import patch

spec = importlib.util.spec_from_file_location(
    "sync_labels", Path(__file__).resolve().parents[1] / "scripts/sync-labels.py")
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)


class LabelSyncTests(unittest.TestCase):
    def setUp(self):
        self.labels = sync.read_labels()
        self.repo = "rasc-org/trailable"

    def test_taxonomy(self):
        self.assertEqual(len(self.labels), 30)
        self.assertEqual(len({v["name"].casefold() for v in self.labels}), 30)

    def test_dry_run_never_writes(self):
        with patch.object(sync, "paginated", return_value=[]), \
                patch.object(sync, "gh") as gh, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sync.sync(self.repo, self.labels), (30, 0))
            gh.assert_not_called()

    def test_apply_is_additive(self):
        existing = dict(self.labels[0], color="ffffff")
        custom = dict(name="custom", color="222222", description="Keep it")
        def create(*args):
            self.assertEqual(args[:3], ("api", "--method", "POST"))
            return dict(arg.split("=", 1) for arg in args[5::2])
        with patch.object(sync, "paginated", return_value=[existing, custom]), \
                patch.object(sync, "gh", side_effect=create) as gh, \
                contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sync.sync(self.repo, self.labels[:2], True), (1, 1))
            self.assertEqual(gh.call_count, 1)

    def test_idempotent(self):
        with patch.object(sync, "paginated", return_value=self.labels), \
                patch.object(sync, "gh") as gh, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sync.sync(self.repo, self.labels, True), (0, 0))
            gh.assert_not_called()

    def test_case_collision_reported(self):
        existing = dict(self.labels[0], name=self.labels[0]["name"].upper())
        with patch.object(sync, "paginated", return_value=[existing]), \
                patch.object(sync, "gh") as gh, contextlib.redirect_stdout(io.StringIO()):
            self.assertEqual(sync.sync(self.repo, self.labels[:1], True), (0, 1))
            gh.assert_not_called()

    def test_reject_other_org(self):
        with self.assertRaises(ValueError):
            sync.repo_path("other-org/repo")

    def test_paginate(self):
        with patch.object(sync, "gh", return_value=[[1], [2]]) as gh:
            self.assertEqual(sync.paginated("example"), [1, 2])
            gh.assert_called_once_with("api", "--paginate", "--slurp", "example")

    def test_all_skips_archived_disabled_and_foreign(self):
        with patch.object(sync, "paginated", return_value=[
            {"full_name": "rasc-org/b"}, {"full_name": "rasc-org/a"},
            {"full_name": "rasc-org/archive", "archived": True},
            {"full_name": "rasc-org/off", "disabled": True},
            {"full_name": "other-org/x"},
        ]):
            self.assertEqual(sync.org_repositories(), ["rasc-org/a", "rasc-org/b"])


if __name__ == "__main__":
    unittest.main()
