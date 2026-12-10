class HTMLNode():
    def __init__(self, tag = None, value = None, children = None, props = None):
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props
        
        
        if not tag:
            self.tag = ""

        if not value:
            if not children:
                self.children = []

        if not children:
            if not value:
                self.value = ""

        self.props = props
        
    def to_html(self):
        raise NotImplementedError
        
    def props_to_html(self):
        if not self.props or len(self.props) == 0:
            return ""
        
        formatted = ""
        
        for att in self.props:
            formatted += f' {att}="{self.props[att]}"'
        
        return formatted
    
    def __repr__(self):
        return f"tag={self.tag}, value={self.value}, children={self.children}, props={self.props}"
    
        
        