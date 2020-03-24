from fp2md.book.book_handlers import BookHandler, RootHandler, ChapterHandler, TopicHandler
from fp2md.book.chapter_writer import ChapterWriter, Filer
from fp2md.filing import DirectoryConfig
from fp2md.visitor import MapVisitor
from fp2md.node_handlers import Node


class Author(MapVisitor):
    ICONS_AND_TAGS = {'gohome': '{frontmatter}',
                      'pencil': '{mainmatter}',
    }

    def __init__(self, filer: Filer, directory_config: DirectoryConfig):
        MapVisitor.__init__(self)
        writer = ChapterWriter(filer, directory_config)
        self.at_first_chapter = True
        self.has_front_matter = False
        self.handlers = BookHandler.build(writer, RootHandler, ChapterHandler, TopicHandler)

    def start_converting(self, node: Node):
        # print('converting %s' % node)
        for handler in self.handlers:
            if handler.can_handle(node):
                handler.start_converting(node)
                return
        raise ValueError('cannot handle node %s depth:%d' % (node.get('TEXT'), node.depth))

    def finish_converting(self, node):
        for handler in self.handlers:
            if handler.can_handle(node):
                handler.finish_converting(node)
                return
        raise ValueError('cannot handle node %s depth:%d' % (node.get('TEXT'), node.depth))

    def finished(self):
        pass


