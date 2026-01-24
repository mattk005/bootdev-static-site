from markdown_to_blocks import markdown_to_blocks, block_to_block_type
from block_types import BlockType
import unittest


class TestBlockToBlockType(unittest.TestCase):
    def test_unordered_list(self):
        block = "- This is the first list item in a list block\n- This is a list item\n- This is another list item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.UNORDERED_LIST)

    def test_ordered_list(self):
        block = "1. This is the first list item in a list block\n2. This is a list item\n3. This is another list item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.ORDERED_LIST)

    def test_ordered_list_no_spaces(self):
        block = "1.This is the first list item in a list block\n2.This is a list item\n3. This is another list item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_ordered_list_out_of_order(self):
        block = "2. This is the first list item in a list block\n3. This is a list item\n1. This is another list item"
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)

    def test_heddings(self):
        blocks = [
            "# This is a heading",
            "## This is a heading",
            "### This is a heading",
            "#### This is a heading",
        ]
        for block in blocks:
            self.assertEqual(block_to_block_type(block), BlockType.HEADING)

    def test_heddings_no_space(self):
        blocks = [
            "#This is a heading",
            "##This is a heading",
            "###This is a heading",
            "####This is a heading",
        ]
        for block in blocks:
            self.assertEqual(block_to_block_type(block), BlockType.PARAGRAPH)

    def test_code_blocks(self):
        block = "```\nthis is a code block```"
        self.assertEqual(block_to_block_type(block), BlockType.CODE)

    def test_quote_block(self):
        block = "> This is the first line of a block quote\n> This the second line\n> This is the third line."
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.QUOTE)

    def test_quote_block_no_space(self):
        block = ">This is the first line of a block quote\n>This the second line\n> This is the third line."
        block_type = block_to_block_type(block)
        self.assertEqual(block_type, BlockType.PARAGRAPH)


class TestMardownToBlocks(unittest.TestCase):
    def test_markdown_to_blocks(self):
        md = """
This is **bolded** paragraph

This is another paragraph with _italic_ text and `code` here
This is the same paragraph on a new line

- This is a list
- with items
"""
        blocks = markdown_to_blocks(md)
        self.assertEqual(
            blocks,
            [
                "This is **bolded** paragraph",
                "This is another paragraph with _italic_ text and `code` here\nThis is the same paragraph on a new line",
                "- This is a list\n- with items",
            ],
        )

    def test_markdown_to_blocks2(self):
        md = """# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.


- This is the first list item in a list block
- This is a list item
- This is another list item
"""
        blocks = markdown_to_blocks(md)

        self.assertEqual(
            blocks,
            [
                "# This is a heading",
                "This is a paragraph of text. It has some **bold** and _italic_ words inside of it.",
                "- This is the first list item in a list block\n- This is a list item\n- This is another list item",
            ],
        )

    def test_markdown_newlines(self):
        md = """# This is a heading

This is a paragraph of text. It has some **bold** and _italic_ words inside of it.






- This is the first list item in a list block
- This is a list item
- This is another list item
"""
        blocks = markdown_to_blocks(md)

        self.assertEqual(
            blocks,
            [
                "# This is a heading",
                "This is a paragraph of text. It has some **bold** and _italic_ words inside of it.",
                "- This is the first list item in a list block\n- This is a list item\n- This is another list item",
            ],
        )
