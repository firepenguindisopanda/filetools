import pytest
from pathlib import Path
from filetools.commands.rename import rename_files
from filetools.utils import safe_rename_file
import logging

# configure logging for tests
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")


def test_rename_files_simple(tmp_path):
    src = tmp_path / "foo.txt"
    src.write_text("data")
    dest_name = "bar.txt"

    rename_files(str(src), dest_name, dry_run=False)
    assert not src.exists()
    assert (tmp_path / dest_name).exists()


def test_rename_files_with_path(tmp_path):
    src = tmp_path / "foo.txt"
    src.write_text("data")

    # supply a relative path for destination
    dest_rel = str(tmp_path / "sub" / "baz.txt")

    rename_files(str(src), dest_rel, dry_run=False)
    assert not src.exists()
    assert (tmp_path / "sub" / "baz.txt").exists()


def test_rename_files_dry_run(tmp_path, caplog):
    src = tmp_path / "foo.txt"
    src.write_text("data")

    caplog.set_level(logging.INFO)
    rename_files(str(src), "qux.txt", dry_run=True)
    # file should remain in place
    assert src.exists()
    assert (tmp_path / "qux.txt").exists() is False
    assert "Dry run enabled" in caplog.text
