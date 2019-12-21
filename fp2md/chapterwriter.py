import os
from abc import ABC, abstractmethod
from io import StringIO


class Chapter:
    def __init__(self, title: str):
        self.title = title
        self._contents = StringIO()

    def write(self, text: str):
        self._contents.write(text)

    def contents(self):
        result = self._contents.getvalue()
        self._contents.close()
        return result


class Filer(ABC):
    @abstractmethod
    def file(self, chapter: Chapter):
        pass


class FSFiler(Filer):
    def __init__(self, target_directory: str = None):
        pass

    def file(self, chapter):
        pass


class MockFiler(Filer):
    def __init__(self):
        self._chapters = []

    def file(self, chapter):
        self._chapters.append(chapter)

    def chapters(self):
        return self._chapters


class ChapterWriter:
    def __init__(self, filer: Filer):
        self.filer = filer
        self.current_chapter = None

    def write(self, text):
        self.current_chapter.write(text)

    def chapter(self, title: str):
        self.flush_chapter()
        self.current_chapter = Chapter(title)
        return self.current_chapter

    def flush_chapter(self):
        if self.current_chapter is not None:
            self.filer.file(self.current_chapter)

