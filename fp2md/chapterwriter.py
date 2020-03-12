import os
import shutil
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

    @abstractmethod
    def copy_file(self, source_path, target_file_name):
        pass

    def create_dirs(self, local_path):
        pass


class FSFiler(Filer):
    def __init__(self, target_directory: str = None):
        self.target_directory = target_directory

    def copy_file(self, source_path, target_file_name):
        shutil.copyfile(source_path, self.target_file(target_file_name))

    def create_dirs(self, local_path):
        os.makedirs(os.path.join(self.target_directory, local_path), exist_ok=True)

    def file(self, file_name: str, text: str):
        path = self.target_file(file_name)
        with open(path, 'w') as md:
            md.write(text)

    def target_file(self, file_name):
        path = os.path.join(self.target_directory, file_name)
        return path


class MockFiler(Filer):

    def __init__(self):
        self._contents = {}

    def file(self, file_name, contents: str):
        self._contents[file_name] = contents

    def contents(self):
        return self._contents

    def copy_file(self, source_path, target_file_name):
        self._contents[target_file_name] = self._contents[source_path]


class ChapterWriter:
    def __init__(self, filer: Filer, manuscript_dir: str):
        self.filer = filer
        self.manuscript_dir = manuscript_dir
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
        return os.path.join(self.manuscript_dir,'%02d0-%s.md' % (self.chapter_number, name))

    def list_chapters(self):
        book_location = os.path.join(self.manuscript_dir, 'Book.txt')
        self.filer.file(book_location, '\n'.join(self.book_chapters))
        sample_location = os.path.join(self.manuscript_dir, 'Sample.txt')
        self.filer.file(sample_location, '\n'.join(self.sample_chapters))

