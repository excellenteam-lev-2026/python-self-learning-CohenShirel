import os
from pathlib import Path


def thats_the_way(directory_path):
    """Return the names of files in the given directory that start with "deep"."""
    directory = Path(directory_path)
    return [
        file_name
        for file_name in os.listdir(directory)
        if file_name.startswith("deep") and (directory / file_name).is_file()
    ]


if __name__ == '__main__':
    print(thats_the_way('.'))
