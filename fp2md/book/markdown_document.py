import string
from io import StringIO

TABLE = str.maketrans('', '', string.punctuation)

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
        name = self.title.translate(TABLE).replace(' ', '-')
        return '%02d0-%s.md' % (self.chapter_number, name)

    def new_page(self):
        self.append_text('\n\n\\newpage\n\n')

    def append_heading(self, text: str, depth: int):
        if len(text) > 0:
            self.append_text(self.heading(text, depth))

    def append_image_link(self, node_text, location, decoration):
        self.append_text('\n\n![%s](%s)%s\n\n' % (node_text, location, decoration))

