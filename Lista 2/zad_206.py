# lista 2 zadanie 6

import os

def find(path: str, filename: str) -> list:
    """Finds paths to files given as a filename value and
       returns them in a list"""
    list_of_directories = []
    path_to_file = os.path.join(path, filename)

    if os.path.exists(path_to_file):
        list_of_directories.append(path_to_file)

    for dir in os.listdir(path):
        path_to_dir = os.path.join(path, dir)

        if os.path.isdir(path_to_dir):
            list_of_directories.extend(find(path_to_dir, filename))

    return list_of_directories

if __name__ == "__main__":
    path=r'C:\Users\kryst\Desktop'
    print(find(path,"dokument1.txt"))