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

from convert import BranchListingFormatter, Converter, Heading

MANUSCRIPT_PATH = 'manuscript'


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
    if len(missing) > 0 or len(unexpected) > 0:
        print('\nDifferences found in %s!\n' % title)
        print_diff('** Missing **', missing)
        print_diff('** Unexpected **', unexpected)
    else:
        print('\nNo differences in %s :)\n' % title)


def dir_diff(source_directory, expected_filenames):
    d = os.path.join('manuscript', source_directory)
    if not os.path.isdir(d):
        print('\ndirectory %s missing' % d)
        return
    actual_filenames = os.listdir(d)
    diff(source_directory, expected_filenames, actual_filenames)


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
                print('unexpected file %s not in Book.txt' % fname)

    # TODO: Match headings, branches per chapter
    # Assumes one chapter per top level branch: check chapter file name matches title
    # check headings match branches
    #   find all headings
    #   find all branches and convert to headings
    #   compare and diff
            with open(fpath) as chapter_text:
                for line in chapter_text:
                    if line.startswith('#'):
                        headings.append(line.strip())
    formatter = BranchListingFormatter()
    Converter(os.path.join(MANUSCRIPT_PATH, 'contents.mm'), formatter=formatter)
    print('headings not in map\n')
    branches = formatter.branches()
    for heading in headings:
            if heading not in branches:
                print(heading)
    print('\nmap items not in markdown headings\n')
    for heading in formatter.headings():
        md = heading.markdown()
        if md not in headings:
            print(heading.breadcrumbs())
    dir_diff('resources',formatter.images())
    dir_diff('code',formatter.code())
    dir_diff('../videos',formatter.videos())
    return

if __name__ == '__main__':
    map_diff()



