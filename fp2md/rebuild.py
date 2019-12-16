"""
Reverse engineer a (text) skeleton from a manuscript directory
"""
import os
import re

with open('data/manuscript/Book.txt') as book:
    pattern = re.compile('^#+')
    for row in book:
        md_file = row.strip()
        chapter = md_file.strip()[4:-3]
        chapter = chapter.replace('-',' ')
        # print(chapter)
        md_path = os.path.join('data/manuscript', md_file)
        with open(md_path) as chapter_text:
            for line in chapter_text:
                if line.startswith('#'):
                    indent = line.index(' ') * ' '
                    branch = pattern.sub('', line).strip()
                    print(branch)