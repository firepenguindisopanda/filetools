import pytest
from filetools.utils import safe_move_file
from pathlib import Path
import logging
from typing import List, Optional

level: str = "INFO"

logging.basicConfig(
    level=getattr(logging, level.upper()),
    format="%(asctime)s - %(levelname)s - %(message)s",
)

def test_safe_move_file():
    # create a test file
    source = Path("test_source.txt")
    destination = Path("test_destination/test_source.txt")

    with open(source, "w") as f:
        f.write("This is a test file.")
        # test moving the file
    result = safe_move_file(source, destination)
    assert result == True
    assert not source.exists()
    assert destination.exists()
    # clean up
    destination.unlink()
    destination.parent.rmdir()

