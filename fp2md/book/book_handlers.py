import os
from abc import ABC

from fp2md.book.chapter_writer import ChapterWriter
from fp2md.book.markdown_document import Cover, Chapter
from fp2md.node_handlers import NodeHandler, Node


class BookHandler(NodeHandler, ABC):
    def __init__(self, writer: ChapterWriter):
        self.writer = writer

    @classmethod
    def build(cls, writer: ChapterWriter, *handler_classes):
        handlers = [handler_class(writer) for handler_class in handler_classes]
        return handlers

    def convert_html_in(self, node: Node):
        html = node.map_node.find('richcontent')
        self.writer.add_converted_html(html)


class RootHandler(BookHandler):
    def finish_converting(self, node: Node):
        self.writer.list_chapters()

    def can_handle(self, node: Node):
        return node.depth == 0

    def start_converting(self, node: Node):
        title = node.get('TEXT')
        title = title.replace('\n', ' ') if title else ''
        cover = Cover(title, 'Romilly Cocking')
        self.writer.start_markdown_document(cover, False, False)
        self.writer.finish_document()


class ChapterHandler(BookHandler):
    def __init__(self, writer: ChapterWriter):
        BookHandler.__init__(self, writer)
        self.chapter_number = 1

    def finish_converting(self, node: Node):
        self.writer.finish_document()

    def start_converting(self, node: Node):
        icons = node.icons()
        is_in_sample = 'button_ok' in icons
        is_in_book = 'button_cancel' not in icons
        chapter = Chapter(node.get('TEXT'), self.chapter_number)
        self.writer.start_markdown_document(chapter, is_in_book, is_in_sample)
        self.convert_html_in(node)
        self.chapter_number += 1

    def can_handle(self, node: Node):
        return node.depth == 1


class TopicHandler(BookHandler):
    LANGUAGES = {
        'sh': 'bash',
        'c': 'c',
        'py': 'python',
    }

    def start_converting(self, node: Node):
        if 'broken-line' in node.icons():
            self.new_page()
        if 'image' not in node.icons():
            self.writer.append_heading(node.get('TEXT'), node.depth)
        self.convert_html_in(node)
        self.handle_link(node)

    def can_handle(self, node: Node):
        return node.depth > 1

    def handle_link(self, node):
        link_text = node.get('LINK')
        if link_text is None or link_text.startswith('http'):
            return # TODO: handle web links
        _, extension = os.path.splitext(link_text)
        extension = extension[1:]
        if extension in ['jpg','jpeg','png','gif','svg']:
            self.writer.add_image(link_text,
                                  node.map_directory,
                                  node.get('TEXT'),
                                  node.get_attribute('width'))
            return
        if extension in self.LANGUAGES:
            language = self.LANGUAGES[extension]
            self.writer.append_code(link_text, node.map_directory, language)
        if extension == 'md':
            self.writer.add_markdown(link_text, node.map_directory)
        return

    def finish_converting(self, node: Node):
        pass

    def new_page(self):
        self.writer.new_page()


