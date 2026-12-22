# create-weekly-folders

A Windows-friendly Python command-line tool that creates a series of weekly date-prefixed folders and copies a template file into each folder with the date placeholder replaced.

## Requirements

- Python 3.7 or later (uses only the standard library — no external dependencies required)

## Usage

```text
python create_weekly_folders.py <folder> <template_file> <count>
```

On Windows, you can also use the `py` launcher:

```bat
py create_weekly_folders.py <folder> <template_file> <count>
```

### Positional Parameters

| Parameter | Description |
| --- | --- |
| `folder` | Starting folder name or path whose folder name begins with a valid date in `YYYY-MM-DD` format (for example, `"2026-12-22 Team Sync"` or `"C:\Reports\2026-12-22 Team Sync"`). |
| `template_file` | Path to an existing file whose filename contains the literal placeholder text `YYYY-MM-DD` (for example, `"Weekly Notes YYYY-MM-DD.docx"`). |
| `count` | Number of weekly folders to create (positive integer `>= 1`). The first folder uses the starting date, and each subsequent folder increments the date by 7 days. |

Run with `-h` or `--help` to display CLI help:

```powershell
python create_weekly_folders.py --help
```

## Examples

### PowerShell / Command Prompt (current directory)

```powershell
python create_weekly_folders.py "2026-12-22 Team Sync" "Weekly Notes YYYY-MM-DD.docx" 4
```

Creates:

```text
2026-12-22 Team Sync\Weekly Notes 2026-12-22.docx
2026-12-29 Team Sync\Weekly Notes 2026-12-29.docx
2027-01-05 Team Sync\Weekly Notes 2027-01-05.docx
2027-01-12 Team Sync\Weekly Notes 2027-01-12.docx
```

### Full Windows Paths

```bat
py create_weekly_folders.py "C:\Reports\2026-12-22 Team Sync" "C:\Templates\Notes_YYYY-MM-DD.txt" 3
```

Creates folders under `C:\Reports\` and copies `Notes_YYYY-MM-DD.txt` into each as `Notes_2026-12-22.txt`, `Notes_2026-12-29.txt`, and `Notes_2027-01-05.txt`.

### Bare Date Folder Name

```bat
py create_weekly_folders.py "2026-02-24" "backup_YYYY-MM-DD.log" 2
```

Creates `2026-02-24\backup_2026-02-24.log` and `2026-03-03\backup_2026-03-03.log`.

## Behavior & Validation

- **Date arithmetic:** Uses `datetime.date` and `timedelta(days=7)`, so month boundaries, year boundaries, and leap years are handled automatically.
- **Placeholder replacement:** Replaces all occurrences of the literal text `YYYY-MM-DD` in the template filename with that folder's date.
- **Metadata & overwriting:** Copies files with `shutil.copy2`, preserving file metadata and overwriting a destination file if one with the exact same name already exists.
- **Parent directories:** Creates missing parent directories along the target folder path if needed.
- **Validation:** Verifies that:
  - The folder name starts with a valid calendar date in `YYYY-MM-DD` format (rejecting invalid dates such as `2026-02-30`).
  - `template_file` exists, is a file (not a directory), and includes `YYYY-MM-DD` in its filename.
  - `count` is a positive integer (`>= 1`).

## Exit Codes

| Code | Meaning |
| --- | --- |
| `0` | Success |
| `1` | Validation or filesystem error |
| `2` | Invalid command-line arguments (from `argparse`) |
