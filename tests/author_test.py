import unittest

from hamcrest import assert_that, equal_to, contains_string

from author import Author
from chapterwriter import MockFiler


class AuthorTestCase(unittest.TestCase):
    def test_formats_heading(self):
        assert_that(Author.heading('foo', 0), equal_to('# foo'))
        assert_that(Author.heading('bar', 1), equal_to('## bar'))

    def test_files_chapters(self):
        filer = MockFiler()
        map = "<map><node><node TEXT='Introduction'><node TEXT='About the author'/></node></node></map>"
        Author(filer).visit(map)
        self.assertEqual(1, len(filer.chapters()))
        chapter1 = filer.chapters()[0]
        assert_that(chapter1.title, equal_to('Introduction'))
        assert_that(chapter1.contents(), contains_string('# Introduction'))


if __name__ == '__main__':
    unittest.main()
