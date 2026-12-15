import unittest
from text_links import parse_links

class LinkParsingTests(unittest.TestCase):
    def test_named_links(self):
        self.assertEqual(parse_links("Lecture 1:https://example.com/a.mp4"), [("Lecture 1", "https://example.com/a.mp4")])

    def test_http_and_unnamed(self):
        self.assertEqual(parse_links("http://example.org/file.pdf"), [("File 001", "http://example.org/file.pdf")])

    def test_empty_and_notes(self):
        self.assertEqual(len(parse_links("\\n# heading\\nBroken entry\\nA | https://example.org/a?x=1:2\\n")), 1)

if __name__ == "__main__":
    unittest.main()
