import unittest

from hamcrest import assert_that, equal_to

from fp2md.map_diff import image_match


class ImageTestCase(unittest.TestCase):
    def test_recognise_image_lines(self):
        assert_that(image_match('![](resources/foo.jpg)'), equal_to('resources/foo.jpg'))
        self.assertIsNotNone(image_match('![](resources/foo.jpeg)'))
        self.assertIsNotNone(image_match('![](resources/foo.png)'))


if __name__ == '__main__':
    unittest.main()
