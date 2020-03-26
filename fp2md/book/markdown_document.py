import string
from abc import ABC, abstractmethod
from io import StringIO

TABLE = str.maketrans('', '', string.punctuation)


class MarkdownDocument(ABC):
    def __init__(self):
        self._contents = StringIO()

    def append_text(self, text: str):
        self._contents.write(text)

    @staticmethod
    def heading(text: str, depth: int):
        return '\n\n%s %s\n\n' % (((1 + depth) * '#'), text)

    def contents(self):
        result = self._contents.getvalue()
        self._contents.close()
        return result

    def new_page(self):
        self.append_text('\n\n\\newpage\n\n')

    def append_heading(self, text: str, depth: int):
        if len(text) > 0:
            self.append_text(self.heading(text, depth))

    def append_image_link(self, node_text, location, decoration):
        self.append_text('\n\n![%s](%s)%s\n\n' % (node_text, location, decoration))

    @abstractmethod
    def file_name(self):
        pass


class Cover(MarkdownDocument):
    def __init__(self, title, author):
        MarkdownDocument.__init__(self)
        self.append_text('---\n')
        self.append_text('fontfamily: FiraSans\n')
        self.append_text('fontfamilyoptions: sfdefault\n')
        self.append_text("title: %s\n" % title)
        self.append_text("author: %s\n" % author)
        self.append_text('---\n')

    def file_name(self):
        return '000-Cover.md'


class Chapter(MarkdownDocument):
    def __init__(self, title: str, chapter_number: int):
        MarkdownDocument.__init__(self)
        self.title = title
        self.chapter_number = chapter_number
        if self.chapter_number == 1:
            self.append_text('{frontmatter}\n\n')
        if self.chapter_number == 2:
            self.append_text('\n\n{mainmatter}\n\n')
        self.new_page()
        self.append_heading(title, 0)

    def file_name(self):
        name = self.title.translate(TABLE).replace(' ', '-')
        return '%02d0-%s.md' % (self.chapter_number, name)


