import os
import shutil

# Folder paths
source_folder = "source_folder"
destination_folder = "destination_folder"


if not os.path.exists(destination_folder):
    os.mkdir(destination_folder)

# Loop
for file_name in os.listdir(source_folder):

    # Checks if file is an image
    if file_name.endswith(".jpg") or file_name.endswith(".png"):

        source_path = os.path.join(source_folder, file_name)
        destination_path = os.path.join(destination_folder, file_name)

        shutil.move(source_path, destination_path)
        print(f"Moved: {file_name}")

print(" Automation complete!")
