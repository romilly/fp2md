from lxml.etree import Element

from chapterwriter import ChapterWriter, Filer
from visitor import MapVisitor


class Author(MapVisitor):
    def __init__(self, filer: Filer):
        MapVisitor.__init__(self)
        self.filer = filer
        self.writer = ChapterWriter(self.filer)

    def convert_node_contents(self, node: Element, parent: Element, depth: int):
        text = node.get('TEXT')
        if depth == 0:
            self.writer.chapter(text)
        self.writer.write(self.heading(text, depth))

    def finished(self):
        self.writer.flush_chapter()

    @staticmethod
    def heading(text: str, depth: int):
        return '%s %s' % (((1+depth) * '#'), text)

