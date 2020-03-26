import os
from xml.etree.ElementTree import tostring
from html2text import HTML2Text

from fp2md.book.markdown_document import MarkdownDocument
from fp2md.filing import BookFiler
from fp2md.helpers import read


class ChapterWriter:
    def __init__(self, filer: BookFiler):
        self.filer = filer
        self.html_converter = HTML2Text(out=self.append_text)
        self.current_document = None
        self.has_front_matter = False
        self.book_chapters = []
        self.sample_chapters = []
        self.filer.create_dirs()

    # def manuscript_dir(self):
    #     return self.directory_config.MANUSCRIPT

    def append_text(self, text):
        self.current_document.append_text(text)

    @staticmethod
    def heading(text: str, depth: int):
        return '\n\n%s %s\n\n' % (((1 + depth) * '#'), text)

    def start_markdown_document(self, document: MarkdownDocument, is_in_book=True, is_in_sample=False):
        self.current_document = document
        if is_in_sample:
            self.sample_chapters.append(document.file_name())
        if is_in_book:
            self.book_chapters.append(document.file_name())

    def new_page(self):
        self.current_document.new_page()

    # def file_name_for(self, document: MarkdownDocument):
    #     return os.path.join(self.manuscript_dir(), document.file_name())

    def list_chapters(self):
        book_location = 'Book.txt'
        self.filer.file_document(book_location, '\n'.join(self.book_chapters))
        sample_location = 'Sample.txt'
        self.filer.file_document(sample_location, '\n'.join(self.sample_chapters))

    def add_converted_html(self, html):
        if html is not None and len(html):
            html_text = tostring(html).decode('utf-8')
            self.html_converter.handle(html_text)

    def add_image(self, link_text: str, directory: str, node_text: str, width):
        file_source = os.path.join(directory, link_text)
        self.filer.copy_image(file_source, os.path.basename(link_text))
        decoration = '{ width=%s }' % width if width else '{ width=75% }'
        self.current_document.append_image_link(node_text,
                                                self.filer.relative_image_location(link_text),
                                                decoration)

    def append_heading(self, text: str, depth: int):
        if len(text) > 0:
            self.append_text(self.heading(text, depth))

    def add_markdown(self, link_text: str, directory: str):
        self.append_text(self.read_map_link(directory, link_text))

    @staticmethod
    def read_map_link(directory, link_text):
        file_source = os.path.join(directory, link_text)
        text = read(file_source)
        return text

    def append_code(self, link_text: str, directory: str, language: str):
        self.append_text('\n\n```%s\n' % language)
        self.append_text(self.read_map_link(directory, link_text))
        self.append_text('```\n')

    def finish_document(self):
        self.filer.file_document(self.current_document.file_name(), self.current_document.contents())

    def chapter_number(self):
        return self.current_document.chapter_number
