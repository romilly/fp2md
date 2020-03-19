from abc import ABC, abstractmethod
from xml.etree.ElementTree import Element


class Node:
    def __init__(self, map_node: Element, map_directory: str, depth: int = 0):
        self.map_node = map_node
        self.map_directory = map_directory
        self.depth = depth

    def children(self):
        return [Node(child, self.map_directory, self.depth+1) for child in self.map_node.findall('node')]

    def get(self, name):
        return self.map_node.get(name)

    def icons(self):
        result = []
        icons = self.map_node.findall('icon')
        if len(icons):
            for icon in icons:
                id = icon.get('BUILTIN')
                if id:
                    result.append(id)
        return result


class NodeHandler(ABC):
    @abstractmethod
    def can_handle(self, node:Node):
        pass

    @abstractmethod
    def start_converting(self, node: Node):
        pass

    @abstractmethod
    def finish_converting(self, node: Node):
        pass

