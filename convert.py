#!/usr/bin/env python3
import logging
import os
import sys

import logzero
from logzero import logger

from filing.filers import FSFiler, Filer
from fp2md.book.author import Author
from fp2md.helpers import read
from fp2md.visitor import RawMap


def convert(path, filer: Filer):
    logzero.loglevel(logging.WARN)
    logger.info('converting %s %s' % (path, filer.target_directory))
    map = RawMap(read(path), path)
    Author(filer, os.path.dirname(path)).visit(map)


def run_converter():
    if len(sys.argv) < 2 or len(sys.argv) > 3:
        print('usage: convert.py path_to_map [targetDirectory]')
    map_path = sys.argv[1]
    if len(sys.argv) > 2:
        target_dir = sys.argv[2]
    else:
        target_dir = None
    fs_filer = FSFiler(target_dir)
    convert(map_path, fs_filer)


if __name__ == '__main__':
    run_converter()
