from htmlnode import *

class ParentNode(HTMLNode):
    
    def __init__(self, tag = None, children = None, props = None):
        value = None
        super().__init__(tag, value, children, props)
        
    def to_html(self):
        if not self.tag:
            raise ValueError("no tag")
        if not self.children:
            raise ValueError("no children")

        
        children_html = ""
        
        for child in self.children:
            children_html += child.to_html()
        
        return f"<{self.tag}>{children_html}</{self.tag}>"
        
        
        