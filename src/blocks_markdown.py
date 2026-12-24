from enum import Enum
from htmlnode import HTMLNode, ParentNode 
from inline_markdown import text_to_textnodes
from textnode import TextNode, TextType, text_node_to_html_node


class BlockType(Enum):
    PARAGRAPH = "paragraph"
    HEADING = "heading"
    CODE = "code"
    QUOTE = "quote"
    UNORDERED_LIST = "unordered list"
    ORDERED_LIST = "ordered list"


def markdown_to_blocks(markdown: str) -> list[str]:
    markdown_blocks = markdown.split("\n\n")
    new_blocks = []
    for block in markdown_blocks:
        if block != "":
            new_blocks.append(block.strip())
    return new_blocks


def block_to_block_type(block: str) -> BlockType:
    for i in range(6):
        heading = (i + 1) * "#" + " "
        if block.startswith(heading):
            return BlockType.HEADING

    if block.startswith("```\n") and block.endswith("```"):
        return BlockType.CODE

    block_lines = block.split("\n")
    for line in block_lines:
        if not line.startswith(">"):
            quote_block = False
            break
        quote_block = True
    if quote_block:
        return BlockType.QUOTE

    for line in block_lines:
        if not line.startswith("- "):
            unordered_list = False
            break
        unordered_list = True
    if unordered_list:
        return BlockType.UNORDERED_LIST

    count = 1
    for line in block_lines:
        if not line.startswith(str(count) + ". "):
            ordered_list = False
            break
        count += 1
        ordered_list = True
    if ordered_list:
        return BlockType.ORDERED_LIST

    return BlockType.PARAGRAPH


def markdown_to_html_node(markdown: str) -> ParentNode:
    markdown_blocks = markdown_to_blocks(markdown)
    children = []
    for block in markdown_blocks:
        html_node = block_to_parent_node(block)
        children.append(html_node)

    return ParentNode("div", children, None)


def block_to_parent_node(block: str) -> ParentNode:
    blocktype = block_to_block_type(block)
    match blocktype:
        case BlockType.PARAGRAPH:
            return paragraph_to_html_node(block)
        case BlockType.HEADING:
            return heading_to_html_node(block)
        case BlockType.CODE:
            return code_to_html_node(block)
        case BlockType.QUOTE:
            return quote_to_html_node(block)
        case BlockType.ORDERED_LIST:
            return ol_to_html_node(block)
        case BlockType.UNORDERED_LIST:
            return ul_to_html_node(block)
        case _:
            raise ValueError("invalid block type")


def text_to_children(text: str) -> list[HTMLNode]:
    text_nodes = text_to_textnodes(text)
    children = []
    for node in text_nodes:
        html_node = text_node_to_html_node(node)
        children.append(html_node)
    return children


def paragraph_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    paragraph = " ".join(lines)
    children = text_to_children(paragraph)
    return ParentNode("p", children)


def heading_to_html_node(block: str) -> ParentNode:
    number = 0
    for char in block:
        if char == "#":
            number += 1
        else:
            break

    if number + 1 >= len(block):
        raise ValueError(f"invalid heading level: {number}")
    text = block[number + 1:]
    children = text_to_children(text)
    return ParentNode(f"h{number}", children)


def code_to_html_node(block: str) -> ParentNode:
    text = block[4:-3]
    raw_text_node = TextNode(text, TextType.TEXT)
    child = text_node_to_html_node(raw_text_node)
    code = ParentNode("code", [child])
    return ParentNode("pre", [code])


def quote_to_html_node(block: str) -> ParentNode:
    lines = block.split("\n")
    new_lines = []
    for line in lines:
        if not line.startswith(">"):
            raise ValueError("invalid quote block")
        new_lines.append(line.lstrip(">").strip())
    quote = " ".join(new_lines)
    children = text_to_children(quote)
    return ParentNode("blockquote", children)


def ol_to_html_node(block: str) -> ParentNode:
    points = block.split("\n")
    html_points = []

    for point in points:
        parts = point.split(". ", 1)
        text = parts[1]
        children = text_to_children(text)
        html_points.append(ParentNode("li", children))
    return ParentNode("ol", html_points)


def ul_to_html_node(block: str) -> ParentNode:
    points = block.split("\n")
    html_points = []

    for point in points:
        text = point[2:]
        children = text_to_children(text)
        html_points.append(ParentNode("li", children))
    return ParentNode("ul", html_points)


def extract_title(markdown: str) -> str:
    lines = markdown.split("\n")
    title_line = lines[0]
    if not title_line.startswith("#"):
        raise ValueError("invalid title")
    return title_line.lstrip("# ")
