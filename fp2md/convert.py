import sys

from chapterwriter import Filer, FSFiler
from author import Author


def read(name: str):
    with open(name) as inp:
        result = inp.read()
    return result


def convert(path, filer: Filer):
    Author(filer).visit(read(path))


if __name__ == '__main__':
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print('usage: convert.py path_to_map [targetDirectory]')
    map_path = sys.argv[1]
    if len(sys.argv) > 2:
        target_dir = sys.argv[2]
    else:
        target_dir = None
    convert(map_path, FSFiler(target_dir))
