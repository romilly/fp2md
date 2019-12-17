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


def find_paths():
    missing_files = []
    extra_files = []
    cited_files = []
    with open('data/manuscript/Book.txt') as book:
        pattern = re.compile('^#+')
        for row in book:
            md_file = row.strip()
            md_path = os.path.join('data/manuscript', md_file)
            cited_files.append(md_path)
            if not os.path.isfile(md_path):
                missing_files.append(md_path)
    for fname in os.listdir('data/manuscript'):
        fpath = os.path.join('data/manuscript', fname)
        if fname.endswith('.md') and fpath not in cited_files:
            extra_files.append(fpath)
    # check headings match branches
        # with open(md_path) as chapter_text:
        #     for line in chapter_text:
        #         if line.startswith('#'):
        #             indent = (line.index(' ')-1) * ' '
        #             branch = pattern.sub('', line).strip()
        #             print('%s%s' % (indent, branch))
    return (missing_files, extra_files, cited_files)

print(find_paths())