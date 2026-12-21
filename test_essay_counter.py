import unittest

from essay_counter import count_essay


class TestEssayCounter(unittest.TestCase):
    def test_counts_punctuation_in_total(self):
        count = count_essay("那天，我回家晚了。")
        self.assertEqual(count.total, 9)
        self.assertEqual(count.chinese, 7)
        self.assertEqual(count.punctuation, 2)

    def test_whitespace_not_counted(self):
        count = count_essay("你好 世界\n\n第二段。")
        self.assertEqual(count.total, 8)
        self.assertEqual(count.paragraphs, 2)

    def test_difference_against_target(self):
        count = count_essay("字" * 660)
        self.assertEqual(count.difference(650), 10)
        self.assertEqual(count_essay("字" * 640).difference(650), -10)


if __name__ == "__main__":
    unittest.main()
