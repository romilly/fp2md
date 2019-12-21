from abc import ABC, abstractmethod

from lxml import etree
from lxml.etree import Element


class MapVisitor(ABC):
    def visit(self, mindmap: str):
        fm = etree.XML(mindmap)
        root = fm.find('node')
        for node in root.findall('node'):
            self.visit_node(node)
        self.finished()

    def visit_node(self, node: Element, parent: Element = None, depth: int = 0):
        self.convert_node_contents(node, parent, depth)
        for child in node.findall('node'):
            self.visit_node(child, node, depth+1)

    @abstractmethod
    def convert_node_contents(self, node: Element, parent: Element, depth: int):
        pass

    @abstractmethod
    def finished(self):
        pass


