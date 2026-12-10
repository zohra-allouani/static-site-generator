from htmlnode import *

class LeafNode(HTMLNode):
    
    def __init__(self, tag = None, value = None, props = None):
        children = None
        super().__init__(tag, value, children, props)
       
    
    def to_html(self):
        if not self.value:
            raise ValueError
        
        if not self.tag:
            return self.value
        
        return f"<{self.tag}>{self.value}</{self.tag}>"
    
    def __repr__(self):
          return f"tag={self.tag}, value={self.value}, props={self.props}"
        
    