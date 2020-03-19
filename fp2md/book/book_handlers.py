from abc import ABC

from book.chapter_writer import ChapterWriter
from node_handlers import NodeHandler, Node


class BookHandler(NodeHandler, ABC):
    def __init__(self, writer: ChapterWriter):
        NodeHandler.__init__(self)
        self.writer = writer


class RootHandler(BookHandler):
    def can_handle(self, node: Node):
        return node.depth == 0

    def process(self, node: Node):
        pass

