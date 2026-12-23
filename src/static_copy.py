import os
import shutil


def copy_to_dir(source: str, destination: str) -> None:
    source_path = os.path.abspath(source)
    dest_path = os.path.abspath(destination)
    if os.listdir(dest_path) != []:
        if os.path.exists(dest_path):
            shutil.rmtree(dest_path)
        os.mkdir(dest_path)

    content = os.listdir(source_path)

    for item in content:
        new_path = os.path.join(source_path, item)
        if os.path.isfile(new_path):
            shutil.copy(new_path, destination)
        else:
            new_path = os.path.join(source_path, item)
            new_destination = os.path.join(destination, item)
            os.mkdir(new_destination)
            copy_to_dir(new_path, new_destination)
