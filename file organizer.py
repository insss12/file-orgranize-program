import os
import shutil

file_sources=input("enter your source path to organize")

file_types={
    "Image" : [".jpg", ".png", ".gif"],
    "Video" : [".mp4.", ".avi"],
    "Music" : [".mp3", ".wav", ".flac"],
    "Documents": [".doc", ".pdf", ".txt"],
    "Archives" :[".zip", ".7z"],
}

for folder in file_types.keys():
    os.makedirs(os.path.join(file_sources, folder), exist_ok=True)

for file_names in os.listdir(file_sources):
    full_path=os.path.join(file_sources, file_names)
    print(full_path)

    if os.path.isdir(full_path):
        continue

    for folder_file, extensions in file_types.items():
        for ex in extensions:
            if file_names.lower().endswith(ex):
                shutil.move(full_path, os.path.join(file_sources, folder_file, file_names))
                break

print("Organized successed")

