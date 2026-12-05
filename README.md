# tidy-files

A tiny command-line tool that cleans up a messy folder (like Downloads) by sorting files into `Images`, `Documents`, `Audio`, `Video`, and more.

- No dependencies, just Python 3.9+
- `--dry-run` mode to preview changes safely
- Never overwrites: name clashes become `file (1).ext`
- Skips hidden files and existing subfolders

## Usage

```bash
# Preview first (nothing is moved)
python tidy_files.py ~/Downloads --dry-run

# Then do it for real
python tidy_files.py ~/Downloads
```

Example output:

```
holiday.jpg -> Images/holiday.jpg
report.pdf -> Documents/report.pdf
song.mp3 -> Audio/song.mp3
Moved 3 file(s).
```

## Categories

Images, Documents, Spreadsheets, Presentations, Audio, Video, Archives, Code. Anything else goes to `Other`. Edit the `CATEGORIES` dictionary in `tidy_files.py` to customize.

## Run the tests

```bash
pip install pytest
pytest
```

## Contributing

Ideas welcome: an `--undo` option, custom categories via a config file, or sorting by date. Open an issue or a pull request!

## License

MIT
