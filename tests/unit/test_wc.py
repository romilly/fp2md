import unittest

from hamcrest import assert_that, equal_to

from fp2md.wc import wc


class WcCase(unittest.TestCase):
    def test_wc_returns_word_count(self):
        assert_that(wc('test-data/source/authoring.md'), equal_to(398))


if __name__ == '__main__':
    unittest.main()
