from enum import Enum


class TextType(Enum):
    PLAIN = "text"
    BOLD = "bold"
    ITALIC = "italic"
    CODE = "code"
    LINK = "link"
    IMAGE = "image"
    
class TextNode():
    
    def __init__(self, text: str, text_type : TextType, url = None):
        self.text = text
        self.text_type = text_type     
        self.url = url
        
    def __eq__(self, other: TextNode):
        return (self.text, self.text_type.value, self.url) == (other.text, other,text_type.value, other.url)
    
    def __repr__(self): 
        return f"TextNode({self.text}, {self.text_type.value}, {self.url})"
    

    