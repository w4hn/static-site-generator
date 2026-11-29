import unittest
from htmlnode import HTMLNode, LeafNode, ParentNode


class TestHTMLNode(unittest.TestCase):

    props: dict = {
        "href": "https://boot.dev",
        "target": "/u/wahn"
    }

    def test_props_to_html(self):
        node = HTMLNode("p", "text", None, self.props)
        self.assertEqual(
            node.props_to_html(),
            f' href="{self.props["href"]}" target="{self.props["target"]}"'
        )
        self.assertNotEqual(
            node.props_to_html(),
            # Missing space in the beginning
            f'href="{self.props["href"]}" target="{self.props["target"]}"'
        )

    def test_to_html(self):
        node = HTMLNode("p", "text", None, self.props)
        with self.assertRaises(NotImplementedError):
            node.to_html()

    # Test LeafNode
    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")

    def test_leaf_to_html_a(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.boot.dev"})
        self.assertEqual(
            node.to_html(),
            '<a href="https://www.boot.dev">Click me!</a>'
        )

    def test_repr(self):
        node = LeafNode("a", "Click me!", {"href": "https://www.boot.dev"})
        self.assertEqual(
            node.__repr__(),
            "LeafNode( tag = a value = Click me! props = {'href': 'https://www.boot.dev'})"
        )

    # Test ParentNode
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "I am a child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span>I am a child</span></div>"
        )

    def test_to_html_with_grandchildren(self):
        grandchild = LeafNode("b", "I am a grandchild")
        child_node = ParentNode("span", [grandchild])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>I am a grandchild</b></span></div>"
        )

    def test_to_html_with_multiple_grandchildren(self):
        grandchild = LeafNode("b", "I am a grandchild")
        grandchild2 = LeafNode("i", "I am a grandchild too")
        child_node = ParentNode("span", [grandchild, grandchild2])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>I am a grandchild</b><i>I am a grandchild too</i></span></div>"
        )

    def test_to_html_with_multiple_children(self):
        grandchild = LeafNode("b", "I am a grandchild")
        grandchild2 = LeafNode("i", "I am a grandchild too")
        child_node = ParentNode("span", [grandchild, grandchild2])
        child_node2 = ParentNode("span", [grandchild2])
        parent_node = ParentNode("div", [child_node, child_node2])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>I am a grandchild</b><i>I am a grandchild too</i></span><span><i>I am a grandchild too</i></span></div>"
        )

    def test_to_html_with_grandparent(self):
        grandchild = LeafNode("b", "I am a grandchild")
        grandchild2 = LeafNode("i", "I am a grandchild too")
        child_node = ParentNode("span", [grandchild])
        child_node2 = ParentNode("span", [grandchild2])
        parent_node = ParentNode("div", [child_node])
        parent_node2 = ParentNode("div", [child_node2])
        grandparent = ParentNode("div", [parent_node, parent_node2])
        self.assertEqual(
            grandparent.to_html(),
            "<div><div><span><b>I am a grandchild</b></span></div><div><span><i>I am a grandchild too</i></span></div></div>"
        )


if __name__ == "__main__":
    unittest.main()
