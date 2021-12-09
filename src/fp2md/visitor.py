import os
from abc import ABC, abstractmethod
from lxml import etree
from lxml.etree import Element

from fp2md.node_handlers import Node


class RawMap:
    def __init__(self, map_contents: str, map_location: str):
        self.map_contents = map_contents
        self.map_location = map_location

    def map_directory(self):
        return os.path.split(self.map_location)[0]

# TODO: get rid of Node


class MapVisitor(ABC):

    def visit(self, raw_map: RawMap):
        fm = etree.XML(raw_map.map_contents)
        root = fm.find('node')
        self.visit_node(root)

    def visit_node(self, node: Element, depth: int = 0):
        self.start_converting(node, depth)
        for child in node.findall('node'):
            self.visit_node(child, depth+1)
        self.finish_converting(node, depth)

    @abstractmethod
    def start_converting(self, node: Element, depth: int):
        pass

    @abstractmethod
    def finish_converting(self, node: Element, depth: int):
        pass