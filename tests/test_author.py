import unittest

from hamcrest import assert_that, equal_to, contains_string, is_not

from author import Author
from chapterwriter import MockFiler


class AuthorTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.filer = MockFiler()
        self.author = Author(self.filer)

    def test_formats_heading(self):
        assert_that(self.author.heading('foo', 0), equal_to('# foo\n'))
        assert_that(self.author.heading('bar', 1), equal_to('## bar\n'))

    def test_files_chapters(self):
        # map = "<map><node><node TEXT='Introduction'><node TEXT='About the author'/></node></node></map>"
        map = """
            <map>
                <node>
                    <node TEXT='Introduction'>
                        <node TEXT='About the author'/>
                    </node>
                    <node TEXT='Interesting stuff'/>
                </node>
            </map>"""
        self.author.visit(map)
        self.assertEqual(2, len(self.filer.chapters()))
        contents = self.filer.chapters()['010-Introduction.md']
        assert_that(contents, contains_string('# Introduction'))
        assert_that(contents, contains_string('## About the author'))
        contents = self.filer.chapters()['020-Interesting-stuff.md']
        assert_that(contents, contains_string('# Interesting stuff'))

    def test_files_http_link(self):
        map = """
            <map>
                <node>
                    <node TEXT='Introduction'>
                        <node TEXT='Romilly' LINK='author.jpg'/>
                    </node>
                </node>
            </map>"""
        self.author.visit(map)
        contents = self.filer.chapters()['010-Introduction.md']
        assert_that(contents, contains_string('[Romilly](author.jpg)'))


if __name__ == '__main__':
    unittest.main()
