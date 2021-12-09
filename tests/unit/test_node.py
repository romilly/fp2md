import unittest
from lxml import etree
from fp2md.node_handlers import Node


class NodeTestCase(unittest.TestCase):
    def test_knows_attributes(self):
        root = etree.XML('<foo bar="baz"/>')
        node = Node(root, '')
        self.assertEqual(node.get('bar'), 'baz')

