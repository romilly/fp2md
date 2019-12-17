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

from convert import BranchListingFormatter, Converter


def find_paths():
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
    branches = zip(headings, formatter.branches())
    # for (expected, actual) in branches:
    #     if expected != actual:
    #         print('%s is not %s' % (expected, actual))
    #         break
    return (missing_files, extra_files, cited_files, branches)

mf , ef, c, branches = find_paths()

for (expected, actual) in branches:
    print(expected, actual)