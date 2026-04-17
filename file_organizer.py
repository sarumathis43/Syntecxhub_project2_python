import os
import shutil
from datetime import datetime

# File categories
FILE_TYPES = {
    "Images": [".jpg", ".jpeg", ".png", ".gif"],
    "Documents": [".pdf", ".docx", ".txt"],
    "Videos": [".mp4", ".mkv"],
    "Music": [".mp3", ".wav"],
    "Archives": [".zip", ".rar"]
}

LOG_FILE = "organizer_log.txt"


def get_category(extension):
    for category, extensions in FILE_TYPES.items():
        if extension.lower() in extensions:
            return category
    return "Others"


def get_unique_filename(folder, filename):
    name, ext = os.path.splitext(filename)
    counter = 1

    new_name = filename
    while os.path.exists(os.path.join(folder, new_name)):
        new_name = f"{name}_{counter}{ext}"
        counter += 1

    return new_name


def log_action(message):
    with open(LOG_FILE, "a") as log:
        log.write(f"{datetime.now()} - {message}\n")


def organize_folder(path, dry_run=False):
    if not os.path.exists(path):
        print("❌ Folder not found!")
        return

    for file in os.listdir(path):
        file_path = os.path.join(path, file)

        if os.path.isfile(file_path):
            _, ext = os.path.splitext(file)
            category = get_category(ext)

            target_folder = os.path.join(path, category)
            os.makedirs(target_folder, exist_ok=True)

            new_name = get_unique_filename(target_folder, file)
            target_path = os.path.join(target_folder, new_name)

            if dry_run:
                print(f"[DRY RUN] {file} → {category}/{new_name}")
            else:
                shutil.move(file_path, target_path)
                print(f"Moved: {file} → {category}/{new_name}")
                log_action(f"Moved {file} to {category}/{new_name}")


if __name__ == "__main__":
    folder_path = input("Enter folder path: ")
    mode = input("Dry run? (yes/no): ").lower()

    organize_folder(folder_path, dry_run=(mode == "yes"))