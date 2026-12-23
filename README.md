# Automated File Organizer (SWYNEX Task 2)

## Overview
This Python automation tool eliminates the manual, repetitive task of sorting cluttered directories. It scans a target folder, identifies file types by their extensions, creates categorized subfolders, and automatically moves files into their respective folders while preventing filename collisions.

## Features
- **Automatic Categorization:** Sorts files into `Images`, `Documents`, `Audio`, `Videos`, `Archives`, `Code`, and `Others`.
- **Safe File Handling:** Automatically renames duplicate files (e.g., `report_1.pdf`) instead of overwriting existing data.
- **Zero External Dependencies:** Built entirely using Python's standard `os`, `shutil`, and `pathlib` libraries.

## How to Run
1. Ensure you have **Python 3.x** installed on your system.
2. Clone this repository or download `file_organizer.py`:
   ```bash
   git clone https://github.com
   cd SWYNEX-Python-Automation-Tool
   ```
3. Run the script via terminal or command prompt:
   ```bash
   python file_organizer.py
   ```
4. Enter the full path of the folder you want to organize when prompted.
