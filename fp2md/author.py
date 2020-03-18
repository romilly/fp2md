import os

from lxml.etree import Element
from fp2md.chapterwriter import ChapterWriter, Filer, Chapter
from fp2md.filing import DirectoryConfig
from fp2md.visitor import MapVisitor, RawMap

# TODO: handle linked markdown
class Author(MapVisitor):
    ICONS_AND_TAGS = {'gohome': '{frontmatter}',
                      'pencil': '{mainmatter}',
    }

    def __init__(self, filer: Filer, directory_config: DirectoryConfig):
        MapVisitor.__init__(self)
        self.writer = ChapterWriter(filer, directory_config)
        self.at_first_chapter = True
        self.has_front_matter = False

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
            self.writer.append_heading(text, depth)
            self.handle_link(node)
        self.convert_html_in(node)

    def convert_html_in(self, node):
        html = node.find('richcontent')
        self.writer.add_converted_html(html)

    def finished(self):
        self.writer.finish_previous_chapter()
        self.writer.list_chapters()

    def handle_link(self, node):
        # TODO: handle code
        # TODO: handle markdown
        link_text = node.get('LINK')
        if link_text is None or link_text.startswith('http'):
            return # TODO: handle web links
        _, extension = os.path.splitext(link_text)
        if extension[1:] in ['jpg','jpeg','png','gif','svg']:
            self.writer.add_image(link_text, self.map_directory, node.get('TEXT'))
            return
        if extension == '.md':
            self.writer.add_markdown(link_text, self.map_directory)
        return

    def icons_in(self, node):
        result = []
        icons = node.findall('icon')
        if len(icons):
            for icon in icons:
                id = icon.get('BUILTIN')
                if id:
                    result.append(id)
        return result


