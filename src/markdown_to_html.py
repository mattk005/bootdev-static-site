from HTMLNode import LeafNode, ParentNode
from markdown_to_blocks import markdown_to_blocks, block_to_block_type
from block_types import BlockType
from split_nodes_delimiter import text_to_text_nodes
from textnode import text_node_to_html_node


def text_block_to_parent_with_children(new_block, tag):
    text_nodes = text_to_text_nodes(new_block)
    leaf_nodes = [text_node_to_html_node(node) for node in text_nodes]
    return ParentNode(tag, leaf_nodes)


def list_helper(trimmed_lines, tag):
    child_tag = "li"
    child_nodes = []
    for line in trimmed_lines:
        nodes = text_to_text_nodes(line)
        another_list = []
        for node in nodes:
            another_list.append(text_node_to_html_node(node))
        child_nodes.append(
            ParentNode(
                child_tag,
                another_list,
            )
        )
    return ParentNode(tag, child_nodes)


def handle_ordered_list(block):
    tag = "ol"
    lines = block.split("\n")
    trimmed_lines = [lines[i].lstrip(f"{i + 1}. ") for i in range(len(lines))]
    return list_helper(trimmed_lines, tag)


def handle_unordered_list(block):
    tag = "ul"
    lines = block.split("\n")
    trimmed_lines = [lines[i].lstrip("- ") for i in range(len(lines))]
    return list_helper(trimmed_lines, tag)


def handle_paragraph(block):
    tag = "p"
    block = block.replace("\n", " ")
    return text_block_to_parent_with_children(block, tag)


def handle_heding(block):
    lines = block.split("\n")
    heddings = []
    for line in lines:
        hedding_no = 0
        for char in line:
            if char == "#":
                hedding_no += 1
            else:
                break
        tag = f"h{hedding_no}"
        line = line.lstrip("# ")
        heddings.append(text_block_to_parent_with_children(line, tag))
    return heddings


# def handle_heding(block):
#     line = block.strip()
#     hedding_no = 0
#     for char in line:
#         if char == "#":
#             hedding_no += 1
#         else:
#             break
#     tag = f"h{hedding_no}"
#     line = line.lstrip("# ").strip()
#     return text_block_to_parent_with_children(line, tag)
#


def handle_code(block):
    lines = block.split("\n")
    lines = lines[1:-1]
    text = "\n".join(lines) + "\n"
    leaf = LeafNode("code", text)
    return ParentNode("pre", [leaf])


def handle_quote(block):
    tag = "blockquote"
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        new_lines.append(line.lstrip("> "))
    new_block = " ".join(new_lines)
    return text_block_to_parent_with_children(new_block, tag)


def markdown_to_html(markdown):
    blocks = markdown_to_blocks(markdown)
    block_nodes = []
    for block in blocks:
        node = None
        block_type = block_to_block_type(block)
        match block_type:
            case BlockType.PARAGRAPH:
                node = handle_paragraph(block)
                block_nodes.append(node)
            case BlockType.HEADING:
                # node = handle_heding(block)
                # block_nodes.append(node)
                nodes = handle_heding(block)
                for node in nodes:
                    block_nodes.append(node)
            case BlockType.CODE:
                node = handle_code(block)
                block_nodes.append(node)
            case BlockType.QUOTE:
                node = handle_quote(block)
                block_nodes.append(node)
            case BlockType.UNORDERED_LIST:
                node = handle_unordered_list(block)
                block_nodes.append(node)
            case BlockType.ORDERED_LIST:
                node = handle_ordered_list(block)
                block_nodes.append(node)

    return ParentNode("div", block_nodes).to_html()


#
# md = """
# # Heading 1
# ## Heading 2
# ### Heading 3
#
# > This is a quote with **bold** and _italic_ text
#
# This is a paragraph
# that spans multiple lines and has `inline code`.
#
# - First unordered item
# - Second **bold** item
# - Third _italic_ item
#
# 1. First ordered item
# 2. Second ordered item with `code`
# 3. Third ordered item
#
# ```
# This is a code block
# with _no_ **inline** parsing
# and multiple lines.
# ```
# """

# print(markdown_to_html_node(md).to_html())
