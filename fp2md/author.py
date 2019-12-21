import os

from lxml.etree import Element
from chapterwriter import ChapterWriter, Filer
from visitor import MapVisitor


class Author(MapVisitor):
    def __init__(self, filer: Filer):
        MapVisitor.__init__(self)
        self.filer = filer
        self.writer = ChapterWriter(self.filer)
        self.chapter_number = 1

    def convert_node_contents(self, node: Element, parent: Element, depth: int):
        text = node.get('TEXT')
        if depth == 0:
            self.writer.chapter(text, self.chapter_number)
            self.chapter_number += 1
        link_text = self.get_link_text(node)
        if link_text is not None:
            self.writer.write(link_text)
        else:
            self.writer.write(self.heading(text, depth))

    def finished(self):
        self.writer.flush_chapter()

    @staticmethod
    def heading(text: str, depth: int):
        return '%s %s\n' % (((1+depth) * '#'), text)

    @staticmethod
    def get_link_text(node):
        link_text = node.get('LINK')
        if link_text is None or link_text.startswith('http'):
            return None
        _, extension = os.path.splitext(link_text)
        if extension in ['.jpg','jpeg','png','gif','svg']:
            return'[%s](%s)' % (node.get('TEXT'), link_text)
        return None


