import unittest

from hamcrest import assert_that, contains_string, has_key

from fp2md.book.author import Author
from fp2md.filing import MockFiler, DirectoryConfig, BookFiler
from fp2md.visitor import RawMap


class AuthorTestCase(unittest.TestCase):
    def setUp(self) -> None:
        config = DirectoryConfig('foo')
        self.mock_filer = MockFiler(config)
        self.author = Author(BookFiler(self.mock_filer, config))

    def test_files_chapters(self):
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
        self.assertEqual(5, len(self.mock_filer.contents()))
        contents = self.mock_filer.contents()['manuscript/010-Introduction.md']
        assert_that(contents, contains_string('# Introduction'))
        assert_that(contents, contains_string('## About the author'))
        contents = self.mock_filer.contents()['manuscript/020-Interesting-stuff.md']
        assert_that(contents, contains_string('# Interesting stuff'))

    def test_files_http_link(self):
        self.mock_filer.file('author.jpg', 'dummy jpeg file')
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
        intro = self.mock_filer.contents()['manuscript/010-Introduction.md']
        assert_that(intro, contains_string('[Romilly](resources/images/author.jpg)'))
        assert_that(self.mock_filer.contents(), has_key('manuscript/resources/images/author.jpg'))


if __name__ == '__main__':
    unittest.main()
