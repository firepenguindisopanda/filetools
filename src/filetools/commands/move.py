import logging
from pathlib import Path
from ..utils import get_files_by_pattern, safe_move_file


def move_files(
    source_dir: str, dest_dir: str, pattern: str = "*", dry_run: bool = False
) -> None:
    """Move files matching pattern from source to destination."""
    source_path = Path(source_dir)
    dest_path = Path(dest_dir)
    if not source_path.exists():
        raise FileNotFoundError(f"Source directory {source_dir} does not exist.")
    files = get_files_by_pattern(source_path, pattern)
    # if no files found, log and return
    if not files:
        logging.info(f"No files found in {source_dir} matching pattern '{pattern}'.")
        return
    logging.info(f"Found {len(files)} files to move from {source_dir} to {dest_dir}.")
    if dry_run:
        logging.info("Dry run enabled. No files will be moved.")
        for file_path in files:
            logging.info(f"Would move: {file_path} to {dest_path / file_path.name}")
        return
    move_count = 0
    for file_path in files:
        destination = dest_path / file_path.name
        if safe_move_file(file_path, destination):
            move_count += 1
    logging.info(
        f"Moved {move_count}/{len(files)} files from {source_dir} to {dest_dir}."
    )
