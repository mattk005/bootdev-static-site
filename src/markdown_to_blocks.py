import re
from block_types import BlockType


def markdown_to_blocks(markdown):
    blocks = markdown.split("\n\n")
    blocks = list(map(lambda x: x.strip(), blocks))
    while "" in blocks:
        blocks.remove("")
        # this looks stupid on purpose because i felt like using the map function
    return blocks


def block_to_block_type(block):
    # headdings
    if block.startswith(
        "#"
        # this also could have just been 6 lines of "block.startswith("## ") and so on
    ):
        count = 0
        headding = 0
        for char in block:
            if char == "#":
                count += 1
            elif char == " ":
                headding = count
                break
            else:
                # print(f"{count} #'s found but no space?")
                break
        if 6 >= headding > 0:  # do heddings stop at 6?
            return BlockType.HEADING
    # code blocks
    if "```\n" in block:
        split_blocks = block.split("```\n", 1)
        if "```" in split_blocks[1]:
            return BlockType.CODE

    # I'm not writing this 3 times...

    def helper(block, pattern, block_type):
        split_blocks = block.split("\n")
        for b in split_blocks:
            if b:
                if re.findall(pattern, b):
                    continue
                else:
                    return None
        return block_type

    # def helper(block, pattern, block_type):
    #     split_blocks = block.split("\n")
    #     for b in split_blocks:
    #         # We use re.match to ensure it starts at the beginning of the string
    #         if b and not re.match(pattern, b):
    #             return None
    #     return block_type

    # quote block

    quote = helper(block, r"^>(\s|$)", BlockType.QUOTE)
    if quote:
        return quote

    # unordered list
    unordered_list = helper(block, r"^-\s", BlockType.UNORDERED_LIST)
    if unordered_list:
        return unordered_list
    # ordered list
    ordered_list = helper(block, r"^\d+\.\s", BlockType.ORDERED_LIST)
    if ordered_list:
        my_list = []
        split_blocks = block.split("\n")
        for b in split_blocks:
            if b:
                try:
                    digit = int(b.split(".")[0])
                    my_list.append(digit)
                except ValueError as _:
                    print(
                        "ordered_list check tried to make an int and probably hit an alpha character"
                    )
        probably_ordered_list = True
        for i in range(1, len(my_list)):
            if my_list[i] - 1 != my_list[i - 1]:
                probably_ordered_list = False
        if probably_ordered_list:
            return ordered_list

    return BlockType.PARAGRAPH
