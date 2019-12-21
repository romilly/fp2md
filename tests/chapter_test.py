import unittest

from hamcrest import assert_that, equal_to

from chapterwriter import Chapter


class ChapterTestCase(unittest.TestCase):
    def test_knows_file_name(self):
        self.check_name_from_title('foo', 'foo.md')
        self.check_name_from_title('foo bar', 'foo_bar.md')
        self.check_name_from_title("What's that", 'Whats_that.md')

    def check_name_from_title(self, title, name):
        chapter = Chapter(title, number)
        assert_that(chapter.file_name(), equal_to(name))


if __name__ == '__main__':
    unittest.main()
