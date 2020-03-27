import unittest
from lxml import etree
from fp2md.node_handlers import Node


class NodeTestCase(unittest.TestCase):
    def test_knows_attributes(self):
        root = etree.XML('<foo bar="baz"/>')
        node = Node(root, '')
        self.assertEqual(node.get('bar'), 'baz')
        self.assertEqual(node.get('bar'), 'baz')

    def test_knows_map_attributes(self):
        root = etree.XML('<foo><attribute NAME="width" VALUE="50%"/></foo>')
        node = Node(root, '')
        self.assertEqual(node.get_attribute('width'), '50%')
        self.assertEqual(node.get_attribute('height'), None)
