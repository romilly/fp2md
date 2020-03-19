import os
from abc import ABC, abstractmethod

from lxml import etree
from lxml.etree import Element

from fp2md.helpers import read
from node_handlers import Node


class RawMap:
    def __init__(self, map_contents: str, map_location: str):
        self.map_contents = map_contents
        self.map_location = map_location

    @classmethod
    def from_file(cls, map_location):
        return RawMap(read(map_location), map_location)


class MapVisitor(ABC):
    def __init__(self):
        self.map_directory = None

    def visit(self, raw_map: RawMap):
        self.map_directory = os.path.split(raw_map.map_location)[0]
        fm = etree.XML(raw_map.map_contents)
        root = Node(fm.find('node'))
        self.visit_node(root)
        self.finished()

    def visit_node(self, node: Node):
        self.convert_node_contents(node)
        for child in node.children():
            self.visit_node(child)

    def icons_in(self, node):
        result = []
        icons = node.map_node.findall('icon')
        if len(icons):
            for icon in icons:
                id = icon.get('BUILTIN')
                if id:
                    result.append(id)
        return result

    @abstractmethod
    def convert_node_contents(self, node: Node):
        pass

    @abstractmethod
    def finished(self):
        pass


