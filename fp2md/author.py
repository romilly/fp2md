import os

from lxml.etree import Element, tostring
from html2text import HTML2Text
from chapterwriter import ChapterWriter, Filer, Chapter
from directory_config import DirectoryConfig
from visitor import MapVisitor, RawMap




class Author(MapVisitor):
    ICONS_AND_TAGS = {'gohome': '{frontmatter}',
                      'pencil': '{mainmatter}',
    }

    def __init__(self, filer: Filer, directory_config: DirectoryConfig):
        MapVisitor.__init__(self)
        self.filer = filer
        self.directory_config = directory_config
        self.writer = ChapterWriter(self.filer, self.directory_config)
        self.html_converter = HTML2Text(out=self.writer.append_text)
        self.at_first_chapter = True
        self.has_front_matter = False

    def visit(self, raw_map: RawMap):
        self.directory_config.create_dirs(self.filer)
        MapVisitor.visit(self, raw_map)

    def convert_node_contents(self, node: Element, parent: Element, depth: int):
        text = node.get('TEXT')
        if depth == 0: # it's a new chapter
            icons = self.icons_in(node)
            is_in_sample = 'tick' in icons
            is_in_book = 'cross' not in icons
            if self.at_first_chapter and 'gohome' in icons:
                is_front_matter = True
            else:
                is_front_matter = False
            chapter = Chapter(text, is_in_sample, is_in_book, is_front_matter)
            self.writer.start_chapter(chapter)
        else:
            self.writer.append_text(self.heading(text, depth))
            link_text = self.handle_link(node) or ''
            self.writer.append_text(link_text)
        self.convert_html_in(node)

    def convert_html_in(self, node):
        html = node.find('richcontent')
        if html is not None and len(html):
            html_text = tostring(html).decode('utf-8')
            self.html_converter.handle(html_text)

    def finished(self):
        self.writer.finish_previous_chapter()
        self.writer.list_chapters()

    @staticmethod
    def heading(text: str, depth: int):
        return '%s %s\n' % (((1+depth) * '#'), text)

    def handle_link(self, node):
        link_text = node.get('LINK')
        if link_text is None or link_text.startswith('http'):
            return None # TODO: handle web links
        _, extension = os.path.splitext(link_text)
        if extension[1:] in ['jpg','jpeg','png','gif','svg']:
            file_source = os.path.join(self.map_directory, link_text)
            image_location = self.directory_config.locate(self.directory_config.images, relative_to_manuscript=False, file_name=os.path.basename(link_text))
            self.filer.copy_file(file_source, image_location)
            return'[%s](%s)' % (node.get('TEXT'), self.directory_config.locate(self.directory_config.images, relative_to_manuscript=True, file_name=os.path.basename(link_text)))
        return None

    def icons_in(self, node):
        result = []
        icons = node.findall('icon')
        if len(icons):
            for icon in icons:
                id = icon.get('BUILTIN')
                if id:
                    result.append(id)
        return result


