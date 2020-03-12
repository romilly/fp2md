import sys

from chapterwriter import Filer, FSFiler
from author import Author
from helpers import read
from visitor import RawMap


def convert(path, filer: Filer):
    map = RawMap(read(path), path)
    Author(filer).visit(map)


if __name__ == '__main__':
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print('usage: convert.py path_to_map [targetDirectory]')
    map_path = sys.argv[1]
    if len(sys.argv) > 2:
        target_dir = sys.argv[2]
    else:
        target_dir = None
    convert(map_path, FSFiler(target_dir))
