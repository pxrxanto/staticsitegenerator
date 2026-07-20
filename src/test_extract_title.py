import unittest

from extract_title import extract_title


class TestExtractTitle(unittest.TestCase):
    def test_extract_title(self):
        md = "# Hello"
        self.assertEqual(extract_title(md), "Hello")

    def test_extract_title_strips_whitespace(self):
        md = "#    Hello World   "
        self.assertEqual(extract_title(md), "Hello World")

    def test_extract_title_not_first_line(self):
        md = "Some intro text\n\n# The Real Title\n\nMore content"
        self.assertEqual(extract_title(md), "The Real Title")

    def test_extract_title_ignores_h2(self):
        md = "## Not an h1\n\n# Actual h1"
        self.assertEqual(extract_title(md), "Actual h1")

    def test_extract_title_no_h1_raises(self):
        md = "## Just an h2\n\nSome paragraph text"
        with self.assertRaises(ValueError):
            extract_title(md)


if __name__ == "__main__":
    unittest.main()
