import argparse
from pathlib import Path
import shutil

file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".doc", ".docx", ".txt", ".xls", ".xlsx"],
    "Audio": [".mp3", ".wav", ".flac", ".aac", ".ogg", ".m4a"],
    "Video": [".mp4", ".mov", ".avi", ".mkv"],
    "Other": []
}

def get_category(path: Path) -> str:
    ext = path.suffix.lower()
    for category, extensions in file_types.items():
        if ext in extensions:
            return category
    return "Other"

def make_folder_name(root: Path, category: str) -> str:
    return f"{root.name}_{category}"

def unique_destination(destination: Path) -> Path:
    if not destination.exists():
        return destination
    counter = 1
    base = destination.stem
    ext = destination.suffix
    parent = destination.parent
    while True:
        candidate = parent / f"{base}({counter}){ext}"
        if not candidate.exists():
            return candidate
        counter += 1

def main():
    parser = argparse.ArgumentParser(description="A (relatively) simple file organizer")
    parser.add_argument("--path", required=True, help="Folder to organize")
    args = parser.parse_args()

    root = Path(args.path)

    # Create category folders up front
    for category in file_types:
        (root / make_folder_name(root, category)).mkdir(exist_ok=True)

    for entry in root.iterdir():
        if entry.is_file():
            category = get_category(entry)
            dest_dir = root / make_folder_name(root, category)
            destination = dest_dir / entry.name
            destination = unique_destination(destination)   # <-- use the safety net
            shutil.move(str(entry), str(destination))

if __name__ == "__main__":
    main()