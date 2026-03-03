import pytest
from filetools.utils import get_files_by_pattern
from pathlib import Path
from typing import List, Optional
import logging

level: str = "INFO"
logging.basicConfig(
        level=getattr(logging, level.upper()),
        format="%(asctime)s - %(levelname)s - %(message)s",
    )

def test_get_files_by_pattern():
    # assert that the return variable of the function is a list
    test_directory = Path('src')
    test_pattern = "*"
    ans = get_files_by_pattern(test_directory, test_pattern)
    assert len(ans) > 0
    