from unittest import TestCase
from extract_title import extract_title


class TestExtractTitle(TestCase):
    def test_find_title(self):
        md = """
# Tolkien Fan Club
![JRR Tolkien sitting](/images/tolkien.png)
"""
        title = extract_title(md)
        expected = "Tolkien Fan Club"
        self.assertEqual(title, expected)

    def test_find_title_whitespace(self):
        md = """
#     Tolkien Fan Club    

![JRR Tolkien sitting](/images/tolkien.png)
"""
        title = extract_title(md)
        expected = "Tolkien Fan Club"
        self.assertEqual(title, expected)

    def test_no_title(self):
        md = """
     Tolkien Fan Club    

![JRR Tolkien sitting](/images/tolkien.png)
"""
        with self.assertRaises(Exception):
            extract_title(md)

    def test_wrong_hedding(self):
        md = """
##     Tolkien Fan Club    

![JRR Tolkien sitting](/images/tolkien.png)
"""
        with self.assertRaises(Exception):
            extract_title(md)
