import os
import string
from io import StringIO
from xml.etree.ElementTree import tostring
from html2text import HTML2Text

from fp2md.filing import Filer
from fp2md.helpers import read


class Chapter:
    def __init__(self, title: str, chapter_number: int):
        self.title = title
        self.chapter_number = chapter_number
        self._contents = StringIO()
        if self.chapter_number == 1:
            # TODO: collect title from root
            self.append_text('---\n')
            self.append_text('fontfamily: FiraSans\n')
            self.append_text('fontfamilyoptions: sfdefault\n')
            self.append_text("title: Anastasia builder's guide\n")
            self.append_text("author: Romilly Cocking\n")
            self.append_text('---\n')
            self.append_text('{frontmatter}\n\n')
        if self.chapter_number == 2:
            self.append_text('\n\n{mainmatter}\n\n')
        self.new_page()
        self.append_heading(title, 0)

    def append_text(self, text: str):
        self._contents.write(text)

    @staticmethod
    def heading(text: str, depth: int):
        return '\n\n%s %s\n\n' % (((1 + depth) * '#'), text)

    def contents(self):
        result = self._contents.getvalue()
        self._contents.close()
        return result

    def starting_text(self):
        pass

    def file_name(self):
        # TODO: factor out translate table
        name = self.title.translate(str.maketrans('', '', string.punctuation)).replace(' ', '-')
        return '%02d0-%s.md' % (self.chapter_number, name)

    def new_page(self):
        self.append_text('\n\n\\newpage\n\n')

    def append_heading(self, text: str, depth: int):
        if len(text) > 0:
            self.append_text(self.heading(text, depth))

    def append_image_link(self, node_text, location, decoration):
        self.append_text('\n\n![%s](%s)%s\n\n' % (node_text, location, decoration))


class ChapterWriter:
    def __init__(self, filer: Filer):
        self.filer = filer
        self.directory_config = filer.directory_config
        self.html_converter = HTML2Text(out=self.append_text)
        self.current_chapter = None
        self.has_front_matter = False
        self.book_chapters = []
        self.sample_chapters = []
        self.directory_config.create_dirs(self.filer)

    def manuscript_dir(self):
        return self.directory_config.manuscript

    def append_text(self, text):
        self.current_chapter.append_text(text)

    @staticmethod
    def heading(text: str, depth: int):
        return '\n\n%s %s\n\n' % (((1 + depth) * '#'), text)

    def start_chapter(self, chapter: Chapter, is_in_sample, is_in_book):
        self.current_chapter = chapter
        name = self.file_name_for(self.current_chapter)
        if is_in_sample:
            self.sample_chapters.append(name)
        if is_in_book:
            self.book_chapters.append(name)

    def new_page(self):
        self.current_chapter.new_page()

    def file_name_for(self, chapter: Chapter):
        return os.path.join(self.manuscript_dir(), chapter.file_name())

    def list_chapters(self):
        book_location = os.path.join(self.manuscript_dir(), 'Book.txt')
        self.filer.file(book_location, '\n'.join(self.book_chapters))
        sample_location = os.path.join(self.manuscript_dir(), 'Sample.txt')
        self.filer.file(sample_location, '\n'.join(self.sample_chapters))

    def add_converted_html(self, html):
        if html is not None and len(html):
            html_text = tostring(html).decode('utf-8')
            self.html_converter.handle(html_text)

    def add_image(self, link_text: str, directory: str, node_text: str, width):
        file_source = os.path.join(directory, link_text)
        image_location = self.directory_config.locate(self.directory_config.images, relative_to_manuscript=False,
                                                      file_name=os.path.basename(link_text))
        self.filer.copy_file(file_source, image_location)
        decoration = '{ width=%s }' % width if width else '{ width=75% }'
        self.current_chapter.append_image_link(node_text,
                                               self.relative_image_location(link_text),
                                               decoration)

    def relative_image_location(self, link_text):
        return self.directory_config.locate(self.directory_config.images,
                                            relative_to_manuscript=True,
                                            file_name=os.path.basename(link_text))

    def append_heading(self, text: str, depth: int):
        if len(text) > 0:
            self.append_text(self.heading(text, depth))

    def add_markdown(self, link_text: str, directory: str):
        self.append_text(self.read_map_link(directory, link_text))

    def read_map_link(self, directory, link_text):
        file_source = os.path.join(directory, link_text)
        text = read(file_source)
        return text

    def append_code(self, link_text: str, directory: str, language: str):
        self.append_text('\n\n```%s\n' % language)
        self.append_text(self.read_map_link(directory, link_text))
        self.append_text('```\n')

    def finish_chapter(self):
        name = self.file_name_for(self.current_chapter)
        self.filer.file(name, self.current_chapter.contents())

    def chapter_number(self):
        return self.current_chapter.chapter_number
