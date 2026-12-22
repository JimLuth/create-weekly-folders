#!/usr/bin/env python3
"""Create weekly date-prefixed folders and copy a template file into each."""

from __future__ import annotations

import argparse
from datetime import date, timedelta
from pathlib import Path
import re
import shutil
import sys

DATE_PLACEHOLDER = "YYYY-MM-DD"
DATE_PREFIX_RE = re.compile(r"^(\d{4}-\d{2}-\d{2})(.*)$")


def positive_int(value: str) -> int:
    try:
        parsed = int(value)
    except ValueError as exc:
        raise argparse.ArgumentTypeError(
            f"Count must be a whole number, got {value!r}."
        ) from exc
    if parsed < 1:
        raise argparse.ArgumentTypeError(
            f"Count must be at least 1, got {parsed}."
        )
    return parsed


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description=(
            "Create a sequence of folders starting with a YYYY-MM-DD date "
            "incremented by 7 days each time, and copy a template file into "
            "each folder with 'YYYY-MM-DD' in its filename replaced by that "
            "folder's date."
        )
    )
    parser.add_argument(
        "folder",
        help="Starting folder name or path whose name begins with YYYY-MM-DD.",
    )
    parser.add_argument(
        "template_file",
        help=(
            "Existing file whose filename contains the literal placeholder "
            "'YYYY-MM-DD'."
        ),
    )
    parser.add_argument(
        "count",
        type=positive_int,
        help="Number of folders to create (positive integer).",
    )
    return parser.parse_args(argv)


def split_folder_date(folder_arg: str) -> tuple[Path, date, str]:
    folder_path = Path(folder_arg)
    folder_name = folder_path.name

    match = DATE_PREFIX_RE.match(folder_name)
    if not match:
        raise ValueError(
            f"Folder name {folder_name!r} must start with a date in YYYY-MM-DD format."
        )

    date_part, suffix = match.groups()
    try:
        start_date = date.fromisoformat(date_part)
    except ValueError as exc:
        raise ValueError(
            f"Invalid calendar date {date_part!r} at the start of folder name {folder_name!r}."
        ) from exc

    return folder_path.parent, start_date, suffix


def validate_template_file(file_arg: str) -> Path:
    template_path = Path(file_arg)

    if not template_path.exists():
        raise FileNotFoundError(f"Template file does not exist: {template_path}")
    if not template_path.is_file():
        raise ValueError(f"Template path is not a file: {template_path}")
    if DATE_PLACEHOLDER not in template_path.name:
        raise ValueError(
            f"Template filename {template_path.name!r} must contain "
            f"the placeholder {DATE_PLACEHOLDER!r}."
        )

    return template_path


def create_weekly_folders(folder_arg: str, file_arg: str, count: int) -> None:
    parent_dir, start_date, folder_suffix = split_folder_date(folder_arg)
    template_path = validate_template_file(file_arg)

    for index in range(count):
        current_date = start_date + timedelta(days=7 * index)
        date_str = current_date.isoformat()

        target_folder = parent_dir / f"{date_str}{folder_suffix}"
        target_filename = template_path.name.replace(DATE_PLACEHOLDER, date_str)
        target_file = target_folder / target_filename

        target_folder.mkdir(parents=True, exist_ok=True)
        shutil.copy2(template_path, target_file)

        print(f"[{index + 1}/{count}] Created: {target_folder}")
        print(f"       Copied:  {target_file}")


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    try:
        create_weekly_folders(args.folder, args.template_file, args.count)
    except (ValueError, FileNotFoundError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
