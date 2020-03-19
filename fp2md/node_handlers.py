from abc import ABC, abstractmethod
from xml.etree.ElementTree import Element



class Node:
    def __init__(self, map_node: Element, depth: int = 0):
        self.map_node = map_node
        self.depth = depth

    def children(self):
        return [Node(child, self.depth+1) for child in self.map_node.findall('node')]

    def get(self, name):
        return self.map_node.get(name)


class NodeHandler(ABC):
    def __init__(self):
        self._next_handler = None

    def next_handler(self, handler: 'NodeHandler'):
        self._next_handler = handler

    def handle(self, node: Node):
        if self.can_handle(node):
            self.process(node)
        else:
            self.pass_the_buck(node)

    @abstractmethod
    def can_handle(self, node:Node):
        pass

    @abstractmethod
    def process(self, node: Node):
        pass

    def pass_the_buck(self, node: Node):
        if self._next_handler is None:
            raise ValueError('cannot handle node %s' % node)
        self._next_handler.handle(node)