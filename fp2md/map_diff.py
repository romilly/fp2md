"""
Show the differences between a master map and a markua manuscript, and estimate completeness

Identify
    * Missing or unexpected markdown files (comparing against Book.txt)
    * Branches with no Headings, and vice versa
    * Links that don't match image, Pthyon, or video files

Measure
    * % of copy, using word count atributes in the branches
    * % of artifacts present
"""

import os
import re
import sys

from convert import BranchListingFormatter, Converter


def diff(left, right, out=sys.stdout):
    print('\nMissing\n')
    for l in left:
        if l not in right:
            print(l)
    print('\nUnexpected\n')
    for r in right:
        if r not in left:
            print(r)


def dir_diff(source_directory, expected_filenames):
    d = os.path.join('data/manuscript', source_directory)
    if not os.path.isdir(d):
        print('\ndirectory %s missing' % d)
        return
    actual_filenames = os.listdir(d)
    print('')
    print(source_directory)
    print('')
    diff(expected_filenames, actual_filenames)
    print('')


def map_diff():
    missing_files = []
    extra_files = []
    cited_files = []
    headings = []
    with open('data/manuscript/Book.txt') as book:
        pattern = re.compile('^#+')
        for row in book:
            md_file = row.strip()
            md_path = os.path.join('data/manuscript', md_file)
            cited_files.append(md_path)
            if not os.path.isfile(md_path):
                missing_files.append(md_path)
    for fname in sorted(os.listdir('data/manuscript')):
        fpath = os.path.join('data/manuscript', fname)
        if fname.endswith('.md'):
            if fpath not in cited_files:
                extra_files.append(fpath)

    # check headings match branches
    #   find all headings
    #   find all branches and convert to headings
    #   compare and diff
            with open(fpath) as chapter_text:
                for line in chapter_text:
                    if line.startswith('#'):
                        headings.append(line.strip())
    formatter = BranchListingFormatter()
    Converter('data/manuscript/contents.mm', formatter=formatter)
    diff(headings, formatter.branches())
    dir_diff('resources',formatter.images)
    dir_diff('code',formatter.code)
    dir_diff('videos',formatter.images)
    return

map_diff()



