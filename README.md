# Compresor - Simple File Compression Tool

A basic Python utility to compress and extract files/folders using ZIP format.

## Usage

### Compress a file or folder (Command Line)
```bash
python main.py compress <source> [-o output.zip]
```

Examples:
```bash
python main.py compress document.txt          # creates document.txt.zip
python main.py compress my_folder             # creates my_folder.zip
python main.py compress large_file -o archive.zip
```

### Extract a ZIP archive (Command Line)
```bash
python main.py extract <archive.zip> [-d destination_folder]
```

Examples:
```bash
python main.py extract document.txt.zip       # extracts to document.txt folder
python main.py extract archive.zip -d extracted_contents
```

### Compress files using Interactive Menu
For a user-friendly interface to select files to compress:
```bash
python menu_compresor.py
```

This will display a numbered list of files in the current directory. Simply:
1. Enter the number corresponding to the file you want to compress
2. Confirm with 's' (yes) or 'n' (no)
3. The compressed file will be created with the same name plus `.zip` extension

Examples:
```bash
python menu_compresor.py
# Then follow the on-screen prompts
```

## Requirements
- Python 3.x
- Standard library only (zipfile, os, argparse, sys)

## Notes
- This is a simple educational tool, not a full-featured archiver like WinRAR.
- Compression uses DEFLATE method (standard ZIP).
- The interactive menu (`menu_compresor.py`) is designed for easy file selection without remembering command-line syntax.
