import unittest

from hamcrest import assert_that, equal_to

from chapterwriter import Chapter


class ChapterTestCase(unittest.TestCase):
    def test_knows_file_name(self):
        self.check_name_from_text_and_number('foo', 1,'010-foo.md')
        self.check_name_from_text_and_number('foo bar', 2, '020-foo-bar.md')
        self.check_name_from_text_and_number("What's that", 3, '030-Whats-that.md')

    def check_name_from_text_and_number(self, text, number, name):
        chapter = Chapter(text, number)
        assert_that(chapter.file_name(), equal_to(name))


if __name__ == '__main__':
    unittest.main()
