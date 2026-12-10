import unittest
from textnode import *
from htmlnode import *
from leafnode import *
from parentnode import *

class TestHTMLNode(unittest.TestCase):
    def test_deftag(self):
        node = HTMLNode()
        self.assertEqual(node.tag, "")
    
    def test_novalue(self):
        node = HTMLNode()
        self.assertEqual(len(node.children), 0)
        
    def test_nochildren(self):
        node = HTMLNode(value="text")
        self.assertEqual(node.children, None)
        

class TestTextNode(unittest.TestCase):

    def test_leaf_to_html_p(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.to_html(), "<p>Hello, world!</p>")
    
    def test_nochildren(self):
        node = LeafNode("p", "Hello, world!")
        self.assertEqual(node.children, None)
    
    def test_value(self):
        node = LeafNode("p", "Hello, world!")
        self.assertNotEqual(node.value, None)



class TestTextNode(unittest.TestCase):

    def test_to_html(self):
        node = ParentNode(
        "p",
        [
            LeafNode("b", "Bold text"),
            LeafNode(None, "Normal text"),
            LeafNode("i", "italic text"),
            LeafNode(None, "Normal text"),
        ],
        )

        self.assertEqual(node.to_html(), "<p><b>Bold text</b>Normal text<i>italic text</i>Normal text</p>")
        
    def test_to_html_with_children(self):
        child_node = LeafNode("span", "child")
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(parent_node.to_html(), "<div><span>child</span></div>")


    def test_to_html_with_grandchildren(self):
        grandchild_node = LeafNode("b", "grandchild")
        child_node = ParentNode("span", [grandchild_node])
        parent_node = ParentNode("div", [child_node])
        self.assertEqual(
            parent_node.to_html(),
            "<div><span><b>grandchild</b></span></div>",
        )
        

class TestTextNode(unittest.TestCase):
    def test_eq(self):
        node = TextNode("This is a text node", TextType.BOLD)
        node2 = TextNode("This is a text node", TextType.BOLD)
        self.assertEqual(node, node2)

        
    def test_noteq(self):
        node = TextNode("This is another text node", TextType.ITALIC, "https://boot.dev")
        node2 = TextNode("This is another text node", TextType.ITALIC)
        self.assertNotEqual(node, node2)
    
    def test_defurl(self):
        node = TextNode("This is another text node", TextType.ITALIC)
        self.assertEqual(node.url, None)
        
    def test_inputurl(self):
        node = TextNode("This is another text node", TextType.ITALIC, "https://boot.dev")
        self.assertEqual(node.url, "https://boot.dev")
        

    def test_texttype(self):
        node = TextNode("This is another text node", TextType.ITALIC, "https://boot.dev")
        node2 = TextNode("This is another text node", TextType.BOLD)
        self.assertNotEqual(node, node2)
        
    def test_text(self):
        node = TextNode("This is a text node", TextType.PLAIN)
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(html_node.tag, "")
        self.assertEqual(html_node.value, "This is a text node")
        
    def test_image(self):
        node = TextNode("This is an image node", TextType.IMAGE, "https://boot.dev")
        html_node = TextNode.text_node_to_html_node(node)
        self.assertEqual(len(html_node.props), 2)
        self.assertEqual(html_node.value, "")
        


if __name__ == "__main__":
    unittest.main()