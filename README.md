# File Organizer

Automatically organizes files in a directory by type into categorized folders.

## How to Run

```bash
cd src
python file_organizer.py
```

Or use directly in Python:
```python
from file_organizer import organize_directory
organize_directory("/path/to/messy/folder")
```

## Categories

| Category | Extensions |
|----------|------------|
| Images | jpg, png, gif, svg, etc. |
| Documents | pdf, doc, txt, xlsx, etc. |
| Videos | mp4, mkv, avi, mov, etc. |
| Audio | mp3, wav, flac, etc. |
| Archives | zip, rar, 7z, tar, etc. |
| Code | py, c, java, js, html, etc. |
| Data | json, xml, csv, sql, etc. |
| Others | Anything else |

## Features
- Preview mode (see changes before making them)
- Handles duplicate filenames automatically
- Creates log files of all changes
- Skips hidden files

## Requirements
- Python 3.6+
- No external libraries needed
