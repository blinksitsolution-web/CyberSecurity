"""The evidence command only writes inside the working directory."""

import json
from pathlib import Path

import pytest

from compliance_checks.cli import OutputPathError, confined_output, main
from compliance_checks.evidence import verify_bundle


def test_relative_output_stays_inside_the_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    output = confined_output(Path("evidence") / "bundle.json")
    assert output == (tmp_path / "evidence" / "bundle.json").resolve()
    assert tmp_path.resolve() in output.parents


def test_parent_traversal_and_absolute_paths_are_refused(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    with pytest.raises(OutputPathError):
        confined_output(Path("..") / "outside.json")
    with pytest.raises(OutputPathError):
        confined_output(Path("/tmp/outside.json"))
    with pytest.raises(OutputPathError):
        confined_output(Path(tmp_path))


def test_symlink_that_leaves_the_working_directory_is_refused(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    outside = tmp_path.parent / "outside-dir"
    outside.mkdir()
    link = tmp_path / "link"
    link.symlink_to(outside, target_is_directory=True)
    with pytest.raises(OutputPathError):
        confined_output(Path("link") / "bundle.json")


def test_command_writes_a_hash_checked_bundle_and_refuses_escape(tmp_path, monkeypatch, capsys):
    monkeypatch.chdir(tmp_path)
    assert main(["--profile", "gaps", "--output", "gaps.json"]) == 0
    document = json.loads((tmp_path / "gaps.json").read_text(encoding="utf-8"))
    verify_bundle(document)
    assert document["scope"]["mode"] == "synthetic-gaps"
    captured = capsys.readouterr()
    assert "fail=14" in captured.out

    assert main(["--profile", "illustration", "--output", "../escape.json"]) == 2
    assert "must stay inside" in capsys.readouterr().err
    assert not (tmp_path.parent / "escape.json").exists()
