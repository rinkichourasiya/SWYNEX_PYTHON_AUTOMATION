import os
import shutil
from pathlib import Path

# Define file categories and their corresponding extensions
FILE_CATEGORIES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".bmp", ".svg", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".xlsx", ".pptx", ".csv"],
    "Audio": [".mp3", ".wav", ".aac", ".flac"],
    "Videos": [".mp4", ".mkv", ".mov", ".avi"],
    "Archives": [".zip", ".rar", ".7z", ".tar", ".gz"],
    "Code": [".py", ".js", ".html", ".css", ".java", ".cpp"]
}

def organize_folder(target_directory):
    target_path = Path(target_directory)
    
    if not target_path.exists():
        print(f"Error: The directory '{target_directory}' does not exist.")
        return

    files_moved = 0

    for item in target_path.iterdir():
        # Skip directories and hidden files
        if item.is_dir() or item.name.startswith("."):
            continue

        file_ext = item.suffix.lower()
        destination_folder = "Others"

        # Find the matching category
        for category, extensions in FILE_CATEGORIES.items():
            if file_ext in extensions:
                destination_folder = category
                break

        # Create category folder if it doesn't exist
        category_path = target_path / destination_folder
        category_path.mkdir(exist_ok=True)

        # Handle duplicate filenames safely
        destination_file = category_path / item.name
        counter = 1
        while destination_file.exists():
            destination_file = category_path / f"{item.stem}_{counter}{item.suffix}"
            counter += 1

        # Move the file
        shutil.move(str(item), str(destination_file))
        print(f"Moved: {item.name} -> {destination_folder}/")
        files_moved += 1

    print(f"\nAutomation Complete! Total files organized: {files_moved}")

if __name__ == "__main__":
    # Replace with the path of the folder you want to organize
    folder_to_clean = input("Enter the full path of the folder to organize: ").strip()
    organize_folder(folder_to_clean)