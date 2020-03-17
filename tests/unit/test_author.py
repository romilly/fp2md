import unittest

from hamcrest import assert_that, equal_to, contains_string, has_key

from author import Author
from directory_config import MockFiler, DirectoryConfig
from visitor import RawMap


class AuthorTestCase(unittest.TestCase):
    def setUp(self) -> None:
        self.filer = MockFiler()
        self.author = Author(self.filer, DirectoryConfig())

    def test_formats_heading(self):
        assert_that(self.author.heading('foo', 0), equal_to('# foo\n'))
        assert_that(self.author.heading('bar', 1), equal_to('## bar\n'))

    def test_files_chapters(self):
        # map = "<map><node><node TEXT='Introduction'><node TEXT='About the author'/></node></node></map>"
        contents = """
            <map>
                <node>
                    <node TEXT='Introduction'>
                        <node TEXT='About the author'/>
                    </node>
                    <node TEXT='Interesting stuff'/>
                </node>
            </map>"""
        map = RawMap(contents, '')
        self.author.visit(map)
        self.assertEqual(2, len(self.author.writer.book_chapters))
        contents = self.filer.contents()['manuscript/010-Introduction.md']
        assert_that(contents, contains_string('# Introduction'))
        assert_that(contents, contains_string('## About the author'))
        contents = self.filer.contents()['manuscript/020-Interesting-stuff.md']
        assert_that(contents, contains_string('# Interesting stuff'))

    def test_files_http_link(self):
        self.filer.file('author.jpg', 'dummy jpeg file')
        contents = """
            <map>
                <node>
                    <node TEXT='Introduction'>
                        <node TEXT='Romilly' LINK='author.jpg'/>
                    </node>
                </node>
            </map>"""
        map = RawMap(contents, '')
        self.author.visit(map)
        intro = self.filer.contents()['manuscript/010-Introduction.md']
        assert_that(intro, contains_string('[Romilly](resources/images/author.jpg)'))
        assert_that(self.filer.contents(),has_key('manuscript/resources/images/author.jpg'))


if __name__ == '__main__':
    unittest.main()
