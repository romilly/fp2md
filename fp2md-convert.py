import sys

from logzero import logger

from fp2md.book.author import Author
from fp2md.filing import Filer, FSFiler,  BookStructure
from fp2md.helpers import read
from fp2md.visitor import RawMap


def convert(path, filer: BookStructure):
    mmap = RawMap(read(path), path)
    Author(None).visit(mmap)


def run_converter():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print('usage: convert.py path_to_map [targetDirectory]')
    map_path = sys.argv[1]
    if len(sys.argv) > 2:
        target_dir = sys.argv[2]
    else:
        target_dir = None
    logger.info('converting %s %s' % (map_path, target_dir))
    convert(map_path, BookStructure(FSFiler(target_dir)))


if __name__ == '__main__':
    run_converter()
