import os
import string
from abc import ABC, abstractmethod
from io import StringIO


class Chapter:
    def __init__(self, title: str, number: int):
        self.title = title
        self.number = number
        self._contents = StringIO()

    def file_name(self):
        name = self.title.translate(str.maketrans('', '', string.punctuation)).replace(' ','-')
        return '%02d0-%s.md' % (self.number, name)

    def write(self, text: str):
        self._contents.write(text)

    def contents(self):
        result = self._contents.getvalue()
        self._contents.close()
        return result


class Filer(ABC):
    @abstractmethod
    def file(self, file_name: str, chapter: Chapter):
        pass


class FSFiler(Filer):
    def __init__(self, target_directory: str = None):
        self.target_directory = target_directory or 'manuscript'

    def file(self, file_name, chapter):
        path = os.path.join(self.target_directory, file_name)
        with open(path, 'w') as md:
            md.write(chapter)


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

    def write(self, text):
        self.current_chapter.write(text)

    def chapter(self, title: str, number: int):
        self.flush_chapter()
        self.current_chapter = Chapter(title, number)
        return self.current_chapter

    def flush_chapter(self):
        if self.current_chapter is not None:
            self.filer.file(self.current_chapter.file_name(), self.current_chapter.contents())

