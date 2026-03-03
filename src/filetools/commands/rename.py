import logging
from ..utils import safe_rename_file
from pathlib import Path

def rename_files(source_file: str, new_name: str, dry_run: bool = False) -> None:
    """Rename a file to a new name or move it to a new path.

    The ``new_name`` argument may be a simple filename, in which case the
    file is renamed inside the source directory, or it may include a path.
    When a path component is present the value is treated as the full
    destination (relative to the current working directory or absolute).
    """
    source_path = Path(source_file)
    if not source_path.exists():
        raise FileNotFoundError(f"Source file {source_file} does not exist.")

    # determine destination path.  If the user provided any parent
    # components (``dest.parent`` is anything other than ``'.'``) then
    # respect the path as-is; otherwise keep the file in the same folder as
    # the source file.
    candidate = Path(new_name)
    if candidate.parent != Path("") and candidate.parent != Path("."):
        destination = candidate
    else:
        destination = source_path.parent / candidate

    if dry_run:
        logging.info("Dry run enabled. No files will be renamed.")
        logging.info(f"Would rename: {source_path} to {destination}")
        return

    if safe_rename_file(source_path, destination):
        logging.info(f"Renamed: {source_path} to {destination}")
    else:
        logging.error(f"Failed to rename: {source_path} to {destination}")
