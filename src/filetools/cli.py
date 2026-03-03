import argparse
import sys
import logging
from .utils import setup_logging
from .commands.move import move_files
from .commands.rename import rename_files


def create_parser() -> argparse.ArgumentParser:
    """Create the argument parser for the CLI."""
    parser = argparse.ArgumentParser(
        description="Filetools CLI - Automate file management tasks",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument(
        "--log-level",
        choices=[
            "DEBUG",
            "INFO",
            "WARNING",
            "ERROR",
        ],
        default="INFO",
        help="Set logging level",
    )
    subparser = parser.add_subparsers(dest="command", help="Available commands")
    # Move command
    move_parser = subparser.add_parser("move", help="Move files matching a pattern.")
    move_parser.add_argument("source", help="Source directory")
    move_parser.add_argument("destination", help="Destination directory")
    move_parser.add_argument("--pattern", default="*", help="Pattern to match files")
    move_parser.add_argument(
        "--dry-run", action="store_true", help="Simulate the move operation"
    )
    move_parser.set_defaults(func=move_files)
    # Rename command
    rename_parser = subparser.add_parser("rename", help="Rename a file.")
    rename_parser.add_argument("source", help="Source file")
    rename_parser.add_argument("new_name", help="New name for the file")
    rename_parser.add_argument(
        "--dry-run", action="store_true", help="Simulate the rename operation"
    )
    rename_parser.set_defaults(func=rename_files)
    return parser


def main() -> None:
    """Main entry point for the CLI."""
    args = create_parser().parse_args()
    if not args.command:
        create_parser().print_help()
        sys.exit(1)
    setup_logging(args.log_level)
    try:
        if args.command == "move":
            move_files(args.source, args.destination, args.pattern, args.dry_run)
        elif args.command == "rename":
            rename_files(args.source, args.new_name, args.dry_run)
    except Exception as e:
        logging.error(f"Error occurred: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
