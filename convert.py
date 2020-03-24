#!/usr/bin/env python3
import sys


from fp2md.book.author import Author
from fp2md.filing import Filer, FSFiler, DirectoryConfig
from fp2md.helpers import read
from fp2md.visitor import RawMap


def convert(path, filer: Filer, directory_config=None):
    directory_config = directory_config or DirectoryConfig()
    map = RawMap(read(path), path)
    # TODO: move directory_config from constructor to visit
    Author(filer, directory_config).visit(map)


def run_converter():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print('usage: convert.py path_to_map [targetDirectory]')
    map_path = sys.argv[1]
    if len(sys.argv) > 2:
        target_dir = sys.argv[2]
    else:
        target_dir = None
    # print('converting %s %s' % (map_path, target_dir))
    convert(map_path, FSFiler(target_dir))


if __name__ == '__main__':
    run_converter()
