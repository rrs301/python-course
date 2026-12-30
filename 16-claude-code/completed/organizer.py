# Project 3: Smart Desktop Organizer
# 1. Find the Downloads folder next to this file
from pathlib import Path
from datetime import datetime
import shutil

downloads = Path(__file__).parent / "Downloads"
reports = Path(__file__).parent / "Reports"

# 2. Choose a category from each file's extension
categories = {
    ".jpg": "Images",
    ".png": "Images",
    ".pdf": "Documents",
    ".txt": "Documents",
    ".mp4": "Videos",
    ".zip": "ZIP",
    ".mp3": "Audio",
    ".wav": "Audio",
    ".m4a": "Audio",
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

# 5. Save a report outside Downloads, so it is never sorted
def save_report(moves):
    now = datetime.now()
    reports.mkdir(exist_ok=True)
    report = reports / f"report_{now:%Y-%m-%d_%H-%M-%S}.txt"
    lines = [f"Tidy-up on {now:%Y-%m-%d %H:%M:%S}", f"Moved {len(moves)} files:", ""]
    for file, target in moves:
        lines.append(f"{file.name} -> {target.parent.name}/{target.name}")
    report.write_text("\n".join(lines) + "\n")
    return report

# 6. Ask first, then create folders and move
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
    print("Report saved:", save_report(moves))

if __name__ == "__main__":
    main()