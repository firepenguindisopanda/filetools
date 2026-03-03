import pytest
from filetools.utils import safe_rename_file
from pathlib import Path
import logging
level: str = "INFO"
logging.basicConfig(
    level=getattr(logging, level.upper()),
    format="%(asctime)s - %(levelname)s - %(message)s",
)

def test_safe_rename_file():
    # create a test file
    old_name = Path("test_old_name.txt")
    new_name = Path("test_new_name.txt")
    with open(old_name, "w") as f:
        f.write("This is a test file.")
    
    # test renaming the file in the same directory
    result = safe_rename_file(old_name, new_name)
    assert result is True
    assert not old_name.exists()
    assert new_name.exists()
    new_name.unlink()


def test_safe_rename_file_with_path(tmp_path, monkeypatch):
    # create a file under the temp directory
    src = tmp_path / "folder" / "file.txt"
    src.parent.mkdir(parents=True)
    src.write_text("hello")

    # destination specifies a different directory relative to cwd
    dest_dir = tmp_path / "other"
    dest = dest_dir / "renamed.txt"
    # monkeypatch input to automatically confirm overwrites
    monkeypatch.setattr('builtins.input', lambda: 'y')

    # call with string paths to ensure flexibility
    result = safe_rename_file(str(src), str(dest))
    assert result is True
    assert not src.exists()
    assert dest.exists()

    # cleanup is handled by tmp_path fixture
    