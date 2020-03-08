import os
import string
from abc import ABC, abstractmethod
from io import StringIO


class Chapter:
    def __init__(self, title, is_in_sample, is_in_book, is_frontmatter):
        self.title = title
        self.is_in_sample = is_in_sample
        self.is_in_book = is_in_book
        self.is_frontmatter = is_frontmatter
        self._contents = StringIO()

    def append_text(self, text: str):
        self._contents.write(text)

    def contents(self):
        result = self._contents.getvalue()
        self._contents.close()
        return result

    def starting_text(self):
        pass


class Filer(ABC):
    @abstractmethod
    def file(self, file_name: str, text: str):
        pass


class FSFiler(Filer):
    def __init__(self, target_directory: str = None):
        self.target_directory = target_directory or 'manuscript'

    def file(self, file_name: str, text: str):
        path = os.path.join(self.target_directory, file_name)
        with open(path, 'w') as md:
            md.write(text)


class MockFiler(Filer):
    def __init__(self):
        self._chapters = {}

    def file(self, file_name, contents: str):
        self._chapters[file_name] = contents

    def chapters(self):
        return self._chapters


class ChapterWriter:
    def __init__(self, filer: Filer):
        self.filer = filer
        self.current_chapter = None
        self.chapter_number = 0
        self.has_front_matter = False
        self.book_chapters = []
        self.sample_chapters = []

    def append_text(self, text):
        self.current_chapter.append_text(text)

    def start_chapter(self, chapter: Chapter):
        self.finish_previous_chapter()
        self.chapter_number += 1
        self.current_chapter = chapter
        if self.chapter_number == 1 and chapter.is_frontmatter:
            chapter.append_text('{frontmatter}\n\n')
            self.has_front_matter = True
        if self.chapter_number == 2 and self.has_front_matter:
            chapter.append_text('\n\n{mainmatter}\n\n')
        chapter.append_text('# %s\n\n' % chapter.title)

    def finish_previous_chapter(self):
        if self.current_chapter is None:
            return
        name = self.file_name_for(self.current_chapter)
        if self.current_chapter.is_in_sample:
            self.sample_chapters.append(name)
        if self.current_chapter.is_in_book:
            self.book_chapters.append(name)
        self.filer.file(name, self.current_chapter.contents())

    def file_name_for(self, chapter: Chapter):
        name = chapter.title.translate(str.maketrans('', '', string.punctuation)).replace(' ','-')
        return '%02d0-%s.md' % (self.chapter_number, name)

    def list_chapters(self):
        self.filer.file('Book.txt', '\n'.join(self.book_chapters))
        self.filer.file('Sample.txt', '\n'.join(self.sample_chapters))

