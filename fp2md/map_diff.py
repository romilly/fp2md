#! /usr/bin/python3
# Show the differences between a master map and a markua manuscript, and estimate completeness
#
# Identify
#     * Missing or unexpected markdown files (comparing against Book.txt)
#     * Branches with no Headings, and vice versa
#     * Links that don't match image, Python, or video files
#
# Measure
#     * % of copy, using word count attributes in the branches
#     * % of artifacts present
import os
import re
from typing import List

from author import Author
from directory_config import MockFiler
from visitor import read

MANUSCRIPT_PATH = 'manuscript'
CONTENT_PATH = os.path.join(MANUSCRIPT_PATH, 'contents.mm')
RESOURCES_PATH = os.path.join(MANUSCRIPT_PATH, 'resources')
# IMAGE_RE = re.compile('^!\[\]\((.*\.[png|jpg|jpeg|svg|bmp])\)')
IMAGE_RE = re.compile(r'^!\[\]\((.*\.(jpg|jpeg|png|svg|bmp))\)')


def print_diff(category, items):
    if len(items) > 0:
        print('\n%s\n' % category)
        for item in items: print(item)


def list_diff(first, second):
    return list([l for l in first if l not in second])


def diff(title, left, right):
    missing = list_diff(left, right)
    unexpected = list_diff(right, left)
    print_diffs(missing, title, unexpected)


def print_diffs(missing, title, unexpected):
    missing = sorted(missing)
    unexpected = sorted(unexpected)
    if len(missing) > 0 or len(unexpected) > 0:
        print('\nDifferences found in %s!\n' % title)
        print_diff('** Missing **', missing)
        print_diff('** Unexpected **', unexpected)
    else:
        print('\nNo differences in %s :)\n' % title)


def dir_diff(title: str, source_directory: str, expected_filenames: List[str]):
    if not os.path.isdir(source_directory):
        print('\ndirectory %s missing' % source_directory)
        return
    actual_filenames = os.listdir(source_directory)
    diff(title, expected_filenames, actual_filenames)


def map_diff():
    cited_files = []
    cited_paths = []
    missing_images = []

    # check files in Book.txt exist
    with open(os.path.join(MANUSCRIPT_PATH, 'Book.txt')) as book:
        pattern = re.compile('^#+')
        for row in book:
            md_file = row.strip()
            cited_files.append(md_file)
            md_path = os.path.join(MANUSCRIPT_PATH, md_file)
            cited_paths.append(md_path)
            if not os.path.isfile(md_path):
                print('%s file is missing' % md_path)
    actual_files = sorted(os.listdir(MANUSCRIPT_PATH))

    # process the markdown files
    for fname in actual_files:
        fpath = os.path.join(MANUSCRIPT_PATH, fname)
        if fname.endswith('.md'):
            if fpath not in cited_paths:
                print('file %s is not in Book.txt' % fname)
            with open(fpath) as md:
                for line in md:
                    match = image_match(line.strip())
                    if match is None:
                        continue
                    if not os.path.isfile(os.path.join(MANUSCRIPT_PATH, match)):
                        missing_images.append(match)

    filer = MockFiler()
    author = Author(filer)
    author.visit(read(CONTENT_PATH))
    dir_diff('Mapped Chapters', MANUSCRIPT_PATH, filer.contents().keys())
    print('Missing images')
    print(missing_images)


def image_match(line):
    match = IMAGE_RE.match(line)
    if match is None:
        return None
    return match.group(1)


if __name__ == '__main__':
    map_diff()
