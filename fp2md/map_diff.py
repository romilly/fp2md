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

from author import Author
from chapterwriter import MockFiler
from convert import read

MANUSCRIPT_PATH = 'manuscript'
CONTENT_PATH = os.path.join(MANUSCRIPT_PATH, 'contents.mm')


def map_diff():
    cited_files = []
    headings = []
    with open(os.path.join(MANUSCRIPT_PATH, 'Book.txt')) as book:
        pattern = re.compile('^#+')
        for row in book:
            md_file = row.strip()
            md_path = os.path.join(MANUSCRIPT_PATH, md_file)
            cited_files.append(md_path)
            if not os.path.isfile(md_path):
                print('%s file is missing' % md_path)
    for fname in sorted(os.listdir(MANUSCRIPT_PATH)):
        fpath = os.path.join(MANUSCRIPT_PATH, fname)
        if fname.endswith('.md'):
            if fpath not in cited_files:
                print('file %s is not in Book.txt' % fname)
    filer = MockFiler()
    author = Author(filer)
    author.visit(read(CONTENT_PATH))
    chapters = {}
    for chapter in filer.chapters():
        chapters[chapter.title] = chapter.contents()


if __name__ == '__main__':
    map_diff()
