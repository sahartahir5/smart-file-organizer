import os
import shutil

folder_path = r"C:\Users\sahar\Downloads\TEST_ORGANIZER"

# File type categories
file_types = {
    "Images": [".jpg", ".jpeg", ".png", ".gif", ".webp"],
    "Documents": [".pdf", ".docx", ".doc", ".txt", ".pptx", ".xlsx", ".csv"],
    "Videos": [".mp4", ".mov", ".avi", ".mkv"],
}

# Create folders if they don't exist
for folder_name in ["Images", "Documents", "Videos", "Others"]:
    os.makedirs(os.path.join(folder_path, folder_name), exist_ok=True)

# Go through each item in the folder
for filename in os.listdir(folder_path):
    file_path = os.path.join(folder_path, filename)

    # Skip folders
    if os.path.isdir(file_path):
        continue

    # Get the file extension
    _, ext = os.path.splitext(filename)
    ext = ext.lower()

    moved = False

    # Decide where the file should go
    for category, extensions in file_types.items():
        if ext in extensions:
            destination = os.path.join(folder_path, category, filename)
            shutil.move(file_path, destination)
            moved = True
            break

    # If extension didn't match, move to Others
    if not moved:
        destination = os.path.join(folder_path, "Others", filename)
        shutil.move(file_path, destination)

print("Files organized successfully!")