# Project 3: Smart Desktop Organizer
# 1. Find the Downloads folder next to this file
from pathlib import Path
import shutil

downloads = Path(__file__).parent / "Downloads"

# 2. Choose a category from each file's extension
categories = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".mp4": "Videos",
    ".zip": "ZIP",
}

def get_category(file):
    return categories.get(file.suffix.lower(), "Other")

# 3. Find a free name, so nothing is overwritten
def free_path(folder, file, taken):
    target = folder / file.name
    number = 1
    while target.exists() or target in taken:
        target = folder / f"{file.stem}_{number}{file.suffix}"
        number += 1
    return target

# 4. Plan every move and show a preview
def plan_moves():
    moves = []
    taken = set()
    for item in sorted(downloads.iterdir()):
        if item.is_file() and not item.name.startswith("."):
            target = free_path(downloads / get_category(item), item, taken)
            taken.add(target)
            moves.append((item, target))
    return moves

# 5. Ask first, then create folders and move
def main():
    if not downloads.exists():
        print("No Downloads folder. Run make_sample.py first.")
        return

    moves = plan_moves()
    if not moves:
        print("Nothing to organize.")
        return

    print("Preview:")
    for file, target in moves:
        print(f"  {file.name} -> {target.parent.name}/{target.name}")

    answer = input("Move these files? (yes/no): ").strip().lower()
    if answer != "yes":
        print("Cancelled. Nothing was moved.")
        return

    for file, target in moves:
        target.parent.mkdir(exist_ok=True)
        shutil.move(file, target)
    print(f"Done. Moved {len(moves)} files.")

if __name__ == "__main__":
    main()