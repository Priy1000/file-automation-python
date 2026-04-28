import os
import shutil

# change this to your folder (for example Downloads)
path = "C:/Users/YourName/Downloads"

# loop through all files in the folder
for file in os.listdir(path):
    full_path = os.path.join(path, file)

    # skip if it's already a folder
    if os.path.isdir(full_path):
        continue

    # get file extension
    ext = file.split(".")[-1].lower()

    # decide folder name
    if ext in ["jpg", "jpeg", "png"]:
        folder = "Images"
    elif ext in ["pdf", "docx", "txt"]:
        folder = "Documents"
    elif ext in ["mp3"]:
        folder = "Music"
    elif ext in ["mp4"]:
        folder = "Videos"
    else:
        folder = "Others"

    # create folder if not exists
    folder_path = os.path.join(path, folder)
    if not os.path.exists(folder_path):
        os.mkdir(folder_path)

    # move file
    shutil.move(full_path, os.path.join(folder_path, file))

print("Files organized successfully!")