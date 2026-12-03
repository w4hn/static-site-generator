import unittest
from textnode import TextNode, TextType
from inline_markdown import split_nodes_delimiter, extract_markdown_images, extract_markdown_links, split_node_image, split_node_link, text_to_textnodes


class TestSplitNodes(unittest.TestCase):
    def test_split_node(self):
        node = TextNode("This is text with a `code block` word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word", TextType.TEXT),
            ]
            )
        node2 = TextNode("This is text with an _italic_ word", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node2], "_", TextType.ITALIC)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word", TextType.TEXT),
            ]
            )


    def test_split_node_multiple(self):
        node = TextNode("This is text with a `code block` word and `another` one", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node], "`", TextType.CODE)
        self.assertEqual(
            new_nodes,
            [
                TextNode("This is text with a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" word and ", TextType.TEXT),
                TextNode("another", TextType.CODE),
                TextNode(" one", TextType.TEXT),
            ]
            )

        node2 = TextNode("This is **text** with **some** bold **text**", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node2], "**", TextType.BOLD)
        self.assertEqual(
                new_nodes,
                [
                    TextNode("This is ", TextType.TEXT),
                    TextNode("text", TextType.BOLD),
                    TextNode(" with ", TextType.TEXT),
                    TextNode("some", TextType.BOLD),
                    TextNode(" bold ", TextType.TEXT),
                    TextNode("text", TextType.BOLD),
                    ]
                )

    def test_split_node_list(self):
        node = TextNode("Text _one_.", TextType.TEXT)
        node2 = TextNode("_Text_ two.", TextType.TEXT)
        node3 = TextNode("_Text_ three.", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node, node2, node3], "_", TextType.ITALIC)
        self.assertEqual(
                new_nodes,
                [
                    TextNode("Text ", TextType.TEXT),
                    TextNode("one", TextType.ITALIC),
                    TextNode(".", TextType.TEXT),
                    TextNode("Text", TextType.ITALIC),
                    TextNode(" two.", TextType.TEXT),
                    TextNode("Text", TextType.ITALIC),
                    TextNode(" three.", TextType.TEXT),
                    ]
                )

    def test_split_node_multiple_list(self):
        node = TextNode("Text _one_ has two _italic_ texts.", TextType.TEXT)
        node2 = TextNode("_Text_ two has only one.", TextType.TEXT)
        node3 = TextNode("_Text_ three has _two_ and a **bold** one that gets ignored.", TextType.TEXT)
        new_nodes = split_nodes_delimiter([node, node2, node3], "_", TextType.ITALIC)
        self.assertEqual(
                new_nodes,
                [
                    TextNode("Text ", TextType.TEXT),
                    TextNode("one", TextType.ITALIC),
                    TextNode(" has two ", TextType.TEXT),
                    TextNode("italic", TextType.ITALIC),
                    TextNode(" texts.", TextType.TEXT),
                    TextNode("Text", TextType.ITALIC),
                    TextNode(" two has only one.", TextType.TEXT),
                    TextNode("Text", TextType.ITALIC),
                    TextNode(" three has ", TextType.TEXT),
                    TextNode("two", TextType.ITALIC),
                    TextNode(" and a **bold** one that gets ignored.", TextType.TEXT),
                    ]
                )

    def test_extract_markdown_images(self):
        text = "text with ![markdown](https://www.fancy-image.com). How fancy"
        markdown_images = extract_markdown_images(text)
        self.assertEqual(markdown_images, [("markdown", "https://www.fancy-image.com")])

        text = "![markdown](https://www.fancy-image.com/)"
        markdown_images = extract_markdown_images(text)
        self.assertEqual(markdown_images, [("markdown", "https://www.fancy-image.com/")])

        text = "![markdown](www.fancy-image.com/in_a_box/)"
        markdown_images = extract_markdown_images(text)
        self.assertEqual(markdown_images, [("markdown", "www.fancy-image.com/in_a_box/")])

    def test_extract_markdown_images_multiple(self):
        text = "Look ![test](www.pic1.com) and more ![anotherone](https://another.one/two/and_none) is ![crazy](www.123things.xyz)"
        markdown_images = extract_markdown_images(text)
        self.assertEqual(
                markdown_images,
                [
                    ("test", "www.pic1.com"),
                    ("anotherone", "https://another.one/two/and_none"),
                    ("crazy", "www.123things.xyz"),
                ]
        )

    def test_extract_markdown_links(self):
        text = "text with a [link](https://www.link.com)"
        markdown_link = extract_markdown_links(text)
        self.assertEqual(markdown_link, [("link", "https://www.link.com")])

        text = "text with a [another link](https://www.link.com)"
        markdown_link = extract_markdown_links(text)
        self.assertEqual(markdown_link, [("another link", "https://www.link.com")])

    def test_extract_markdown_links_multiple(self):
        text = "text with a [link](https://www.link.com) and [another](www.another.one/one/two)"
        markdown_link = extract_markdown_links(text)
        self.assertEqual(
                markdown_link,
                [
                    ("link", "https://www.link.com"),
                    ("another", "www.another.one/one/two"),
                ]
        )

    def test_split_images(self):
        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png)",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
            ],
            new_nodes,
        )

        node = TextNode(
            "![image](https://i.imgur.com/zjjcJKZ.png) ende.",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" ende.", TextType.TEXT),
            ],
            new_nodes,
        )

        node = TextNode(
            "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png)",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
            ],
            new_nodes,
        )

        node = TextNode(
                "This is text with an ![image](https://i.imgur.com/zjjcJKZ.png) and another ![second image](https://i.imgur.com/3elNhQu.png) and another ![third](https://third.image).",
            TextType.TEXT,
        )
        new_nodes = split_node_image([node])
        self.assertListEqual(
            [
                TextNode("This is text with an ", TextType.TEXT),
                TextNode("image", TextType.IMAGE, "https://i.imgur.com/zjjcJKZ.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("second image", TextType.IMAGE, "https://i.imgur.com/3elNhQu.png"),
                TextNode(" and another ", TextType.TEXT),
                TextNode("third", TextType.IMAGE, "https://third.image"),
                TextNode(".", TextType.TEXT),
            ],
            new_nodes,
        )

    def test_split_images_multiple(self):
        node1 = TextNode("This is text with an ![image](http://mysource.com)", TextType.TEXT)
        node2 = TextNode("This is text with another ![image](http://mysource.com) crazy right?!", TextType.TEXT)
        new_nodes = split_node_image([node1, node2])
        self.assertListEqual(
            new_nodes,
            [
               TextNode("This is text with an ", TextType.TEXT),
               TextNode("image", TextType.IMAGE, "http://mysource.com"),
               TextNode("This is text with another ", TextType.TEXT),
               TextNode("image", TextType.IMAGE, "http://mysource.com"),
               TextNode(" crazy right?!", TextType.TEXT),
            ]
        )

    def test_split_node_link(self):
        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to youtube](https://www.youtube.com/@bootdotdev)",
            TextType.TEXT,
        )
        new_nodes = split_node_link([node])
        self.assertListEqual(
            new_nodes,
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode(
                    "to youtube", TextType.LINK, "https://www.youtube.com/@bootdotdev"
                    ),
                ]
            )

        node = TextNode(
            "This is text with a link [to boot dev](https://www.boot.dev) and [to boot dev](https://www.boot.dev)",
            TextType.TEXT,
        )
        new_nodes = split_node_link([node])
        self.assertListEqual(
            new_nodes,
            [
                TextNode("This is text with a link ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                TextNode(" and ", TextType.TEXT),
                TextNode("to boot dev", TextType.LINK, "https://www.boot.dev"),
                ]
            )

    def test_text_to_textnodes(self):
        text = "This is **text** with an _italic_ word and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev)"
        new_nodes = text_to_textnodes(text)
        self.assertListEqual(
            new_nodes,
            [
                TextNode("This is ", TextType.TEXT),
                TextNode("text", TextType.BOLD),
                TextNode(" with an ", TextType.TEXT),
                TextNode("italic", TextType.ITALIC),
                TextNode(" word and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
            ]
        )

        text = "**More text** with _more italic_ words and a `code block` and an ![obi wan image](https://i.imgur.com/fJRm4Vk.jpeg) and a [link](https://boot.dev) absolutly crazy!"
        new_nodes = text_to_textnodes(text)
        self.assertListEqual(
            new_nodes,
            [
                TextNode("More text", TextType.BOLD),
                TextNode(" with ", TextType.TEXT),
                TextNode("more italic", TextType.ITALIC),
                TextNode(" words and a ", TextType.TEXT),
                TextNode("code block", TextType.CODE),
                TextNode(" and an ", TextType.TEXT),
                TextNode("obi wan image", TextType.IMAGE, "https://i.imgur.com/fJRm4Vk.jpeg"),
                TextNode(" and a ", TextType.TEXT),
                TextNode("link", TextType.LINK, "https://boot.dev"),
                TextNode(" absolutly crazy!", TextType.TEXT),
            ]
        )


if __name__ == "__main__":
    unittest.main()
