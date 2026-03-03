import logging
import os
from pathlib import Path
from typing import List, Optional


def setup_logging(level: str = "INFO") -> None:
    """Configure logging for the application."""
    logging.basicConfig(
        level=getattr(logging, level.upper()),
        format="%(asctime)s - %(levelname)s - %(message)s",
    )


def get_files_by_pattern(directory: Path, pattern: str = "*") -> List[Path]:
    """Get all files matching a pattern in directory."""
    if not directory.exists():
        raise FileNotFoundError(f"The directory {directory} does not exist.")
    return list(directory.glob(pattern))


def safe_move_file(source: Path, destination: Path) -> bool:
    """Safely move a file, creating directories if needed."""
    try:
        destination.parent.mkdir(parents=True, exist_ok=True)
        source.rename(destination)
        logging.info(f"Moved: {source} to {destination}")
        return True
    except Exception as e:
        logging.error(f"Failed to move {source} to {destination}: {e}")
        return False
    
def safe_rename_file(old_name: Path | str, new_name: Path | str) -> bool:
    """Safely rename a file, creating missing directories and prompting on
    overwrite.

    Parameters
    ----------
    old_name : Path | str
        The current path of the file to rename.
    new_name : Path | str
        Desired destination path. May include directories; they will be
        created if they do not already exist.

    Returns
    -------
    bool
        ``True`` if the operation succeeded (or was cancelled by user in the
        case of an existing target with ``y`` response). ``False`` otherwise.
    """
    try:
        old_path = Path(old_name)
        new_path = Path(new_name)

        if not old_path.exists():
            logging.error(f"File {old_path} does not exist.")
            return False

        # ensure target directory exists (``rename`` doesn't create parent
        # folders automatically).
        if new_path.parent and not new_path.parent.exists():
            new_path.parent.mkdir(parents=True, exist_ok=True)

        if new_path.exists():
            logging.warning(f"File {new_path} already exists. Overwrite? (y/n)")
            response = input().lower()
            if response != "y":
                logging.info("Rename cancelled by user.")
                return False

        old_path.rename(new_path)
        logging.info(f"Renamed: {old_path} to {new_path}")
        return True
    except Exception as e:
        logging.error(f"Failed to rename {old_path} to {new_path}: {e}")
        return False
    
