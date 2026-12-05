"""tidy-files: sort the files in a folder into category subfolders."""

import argparse
import shutil
import sys
from pathlib import Path

CATEGORIES = {
    "Images": {".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".md", ".odt", ".rtf"},
    "Spreadsheets": {".xls", ".xlsx", ".csv", ".ods"},
    "Presentations": {".ppt", ".pptx", ".odp", ".key"},
    "Audio": {".mp3", ".wav", ".flac", ".aac", ".m4a"},
    "Video": {".mp4", ".mkv", ".mov", ".avi", ".webm"},
    "Archives": {".zip", ".tar", ".gz", ".rar", ".7z"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".c", ".cpp", ".json"},
}
OTHER = "Other"


def category_for(path: Path) -> str:
    """Return the category folder name for a file, based on its extension."""
    ext = path.suffix.lower()
    for name, extensions in CATEGORIES.items():
        if ext in extensions:
            return name
    return OTHER


def unique_destination(dest: Path) -> Path:
    """If dest exists, return 'name (1).ext', 'name (2).ext', ... instead."""
    if not dest.exists():
        return dest
    counter = 1
    while True:
        candidate = dest.with_name(f"{dest.stem} ({counter}){dest.suffix}")
        if not candidate.exists():
            return candidate
        counter += 1


def plan_moves(folder: Path) -> list[tuple[Path, Path]]:
    """List (source, destination) pairs. Skips hidden files and subfolders."""
    moves = []
    for item in sorted(folder.iterdir()):
        if item.is_dir() or item.name.startswith("."):
            continue
        dest = folder / category_for(item) / item.name
        moves.append((item, dest))
    return moves


def apply_moves(moves: list[tuple[Path, Path]], dry_run: bool = False) -> int:
    """Perform the moves (or just print them when dry_run). Returns the count."""
    count = 0
    for src, dest in moves:
        final = unique_destination(dest)
        print(f"{src.name} -> {final.parent.name}/{final.name}")
        if not dry_run:
            final.parent.mkdir(exist_ok=True)
            shutil.move(str(src), str(final))
        count += 1
    return count


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="tidy-files",
        description="Sort files in a folder into Images, Documents, Audio, etc.",
    )
    parser.add_argument("folder", type=Path, help="folder to organize")
    parser.add_argument(
        "-n", "--dry-run", action="store_true",
        help="show what would happen without moving anything",
    )
    return parser


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    if not args.folder.is_dir():
        print(f"Error: '{args.folder}' is not a folder.", file=sys.stderr)
        return 1
    moves = plan_moves(args.folder)
    if not moves:
        print("Nothing to organize.")
        return 0
    count = apply_moves(moves, dry_run=args.dry_run)
    verb = "Would move" if args.dry_run else "Moved"
    print(f"{verb} {count} file(s).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
