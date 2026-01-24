from extract_markdown_imgs_and_links import (
    extract_markdown_images,
    extract_markdown_links,
)
from textnode import TextType, TextNode
import textnode


def split_nodes_delimiter(
    old_nodes: list[TextNode], delimiter: str, text_type: TextType
):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        else:
            text = node.text
            if text.count(delimiter) % 2 == 1:
                raise Exception(
                    f"no closing delimiter found for {delimiter}"
                )  # this function will exploade of there's an odd number of delimiters
            elif text.count(delimiter) > 1:  # at least an opening and closing delimiter
                # print(f"at least 2 {delimiter} found")
                split_text = text.split(delimiter)
                for tup in enumerate(split_text):
                    if not tup[1]:  # check for empty string
                        continue
                    elif tup[0] % 2 == 1:  # TextType = text_type for even nodes
                        new_nodes.append(TextNode(tup[1], text_type))
                    else:
                        new_nodes.append(TextNode(tup[1], TextType.TEXT))
            elif text.count(delimiter) == 0:  # plain text nodes
                if text:
                    new_nodes.append(node)
    return new_nodes


def split_nodes_image(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        else:
            text = node.text
            matches = extract_markdown_images(text)
            if matches:
                for match in matches:
                    img_alt = match[0]
                    img_link = match[1]
                    sections = text.split(f"![{img_alt}]({img_link})", 1)
                    if sections[0]:
                        new_nodes.append(TextNode(sections[0], TextType.TEXT))
                    new_nodes.append(TextNode(img_alt, TextType.IMAGE, img_link))
                    # if len(sections) == 2:
                    text = sections[1]

            if text:
                new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes


def split_nodes_link(old_nodes):
    new_nodes = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue
        else:
            text = node.text
            matches = extract_markdown_links(text)
            if matches:
                for match in matches:
                    link_text = match[0]
                    link_link = match[1]
                    sections = text.split(f"[{link_text}]({link_link})", 1)
                    if sections[0]:
                        new_nodes.append(TextNode(sections[0], TextType.TEXT))
                    new_nodes.append(TextNode(link_text, TextType.LINK, link_link))
                    # if len(sections) == 2:
                    text = sections[1]
            if text:
                new_nodes.append(TextNode(text, TextType.TEXT))

    return new_nodes


def text_to_text_nodes(text):
    nodes = [TextNode(text, TextType.TEXT)]
    for type in TextType:
        match type:
            case TextType.TEXT:
                # print(type)
                continue
            case TextType.BOLD:
                # print(type)
                nodes = split_nodes_delimiter(nodes, "**", type)
            case TextType.ITALIC:
                # print(type)
                nodes = split_nodes_delimiter(nodes, "_", type)
            case TextType.CODE:
                # print(type)
                nodes = split_nodes_delimiter(nodes, "`", type)
            case TextType.LINK:
                # print(type)
                nodes = split_nodes_link(nodes)
            case TextType.IMAGE:
                # print(type)
                nodes = split_nodes_image(nodes)
    return nodes
