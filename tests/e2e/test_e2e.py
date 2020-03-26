import os
import shutil
from unittest import TestCase
import unittest
from hamcrest import assert_that, contains_string
from convert import convert
from os.path import join, exists, isfile

# As an end-to-end test, this needs to muck about with the file system.:(
from fp2md.filing import FSFiler, DirectoryConfig, BookFiler

DATA_DIRECTORY = 'test-data'
TEST_DIRECTORY = join(DATA_DIRECTORY,'generated')
MANUSCRIPT =  join(TEST_DIRECTORY, 'manuscript')
IMAGES = join(MANUSCRIPT, 'resources', 'images')


def prepare_test_directories():
    if os.path.exists(TEST_DIRECTORY):
        shutil.rmtree(TEST_DIRECTORY)


def contents_of_manuscript(file_name):
    path = join(MANUSCRIPT, file_name)
    with open(path) as file_to_read:
        return file_to_read.read()


def check_file_contains(chapter, *texts):
    md = contents_of_manuscript(chapter)
    for text in texts:
        assert_that(md, contains_string(text))


def check_image(image_name):
    full_image_path = os.path.join(IMAGES, image_name)
    assert_that(exists(full_image_path) and isfile(full_image_path), 'file <%s> expected but does not exist' % image_name)


class ConverterTest(TestCase):
    def setUp(self) -> None:
        prepare_test_directories()

    def test_converts_simple_map(self):
        test_map = 'MyBook.mm'
        self.convert_test_map(test_map)
        check_file_contains('000-Cover.md', 'title: My Book')
        check_file_contains('010-Introduction.md',
                            '{frontmatter}\n\n\n\n\\newpage\n\n\n\n# Introduction\n\n', 'This is a test book')
        check_file_contains('020-Chapter-One.md',
                            '\n\n{mainmatter}\n\n\n\n\\newpage\n\n\n\n# Chapter One\n\n\n\nText for chapter one \n',
                            '# Author Guid')
        check_file_contains('Book.txt', '010-Introduction.md', '020-Chapter-One.md','030-Chapter-Two.md')
        check_image('road_sign.png')

    def convert_test_map(self, test_map):
        source = join(DATA_DIRECTORY, 'source')
        config = DirectoryConfig(TEST_DIRECTORY)
        fs_filer = BookFiler(FSFiler(config),config)
        # fs_filer = FSFiler(config)
        convert(os.path.join(source, test_map), fs_filer)


if __name__ == '__main__':
    unittest.main()
