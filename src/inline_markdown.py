import re
from textnode import TextNode, TextType


def split_nodes_delimiter(
        old_nodes: list[TextNode],
        delimiter: str,
        text_type: TextType,
        ) -> list[TextNode]:

    new_nodes: list[TextNode] = []

    for node in old_nodes:
        if node.text_type != TextType.TEXT:
            new_nodes.append(node)
            continue

        split_node: list[str] = node.text.split(delimiter)

        if len(split_node) % 2 == 0:
            raise ValueError("invalid markdown formatted section not closed")
        for i in range(len(split_node)):
            if split_node[i] == "":
                continue

            if i % 2 != 0:
                new_nodes.append(TextNode(split_node[i], text_type))
            else:
                new_nodes.append(TextNode(split_node[i], TextType.TEXT))

    return new_nodes


def split_node_image(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        markdown_images = extract_markdown_images(node.text)
        if node.text_type != TextType.TEXT or len(markdown_images) == 0:
            new_nodes.append(node)
            continue

        text = node.text
        for i in range(len(markdown_images)):
            description, link = markdown_images[i]
            split = text.split(f"![{description}]({link})")
            if split[0] != "":
                new_nodes.append(TextNode(split[0], TextType.TEXT))
            new_nodes.append(TextNode(description, TextType.IMAGE, link))
            if len(split) == 2 and i == len(markdown_images) - 1 and split[1] != "":
                new_nodes.append(TextNode(split[1], TextType.TEXT))
            text = ""
            for j in range(1, len(split)):
                text += split[j]
    return new_nodes


def split_node_link(old_nodes: list[TextNode]) -> list[TextNode]:
    new_nodes: list[TextNode] = []
    for node in old_nodes:
        markdown_links = extract_markdown_links(node.text)
        if node.text_type != TextType.TEXT or len(markdown_links) == 0:
            new_nodes.append(node)
            continue

        text = node.text
        for i in range(len(markdown_links)):
            description, link = markdown_links[i]
            split = text.split(f"[{description}]({link})")
            if split[0] != "":
                new_nodes.append(TextNode(split[0], TextType.TEXT))
            new_nodes.append(TextNode(description, TextType.LINK, link))
            if len(split) == 2 and i == len(markdown_links) - 1 and split[1] != "":
                new_nodes.append(TextNode(split[1], TextType.TEXT))
            text = ""
            for j in range(1, len(split)):
                text += split[j]
    return new_nodes


def extract_markdown_images(text: str) -> list[tuple[str, str]]:
    pattern = r"!\[([^\[\]]*)\]\(([^\(\)]*)\)"
    markdown_images = re.findall(pattern, text)
    return markdown_images


def extract_markdown_links(text: str) -> list[tuple[str, str]]:
    pattern = r"(?<!!)\[([^\[\]]*)\]\(([^\(\)]*)\)"
    markdown_link = re.findall(pattern, text)
    return markdown_link


def text_to_textnodes(text) -> list[TextNode]:
    text_node = TextNode(text, TextType.TEXT)
    new_nodes = split_nodes_delimiter([text_node], "**", TextType.BOLD)
    new_nodes = split_nodes_delimiter(new_nodes, "_", TextType.ITALIC)
    new_nodes = split_nodes_delimiter(new_nodes, "`", TextType.CODE)
    new_nodes = split_node_image(new_nodes)
    new_nodes = split_node_link(new_nodes)

    return new_nodes
