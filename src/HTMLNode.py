class HTMLNode:
    def __init__(self, tag=None, value=None, children=None, props=None) -> None:
        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError

    def props_to_html(self):
        if not self.props:
            return ""
        else:
            my_string = ""
            for element in self.props.items():
                key = element[0]
                value = element[1]
                my_string += f' {key}="{value}"'
            return my_string

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, children: {self.children}, {self.props})"


class LeafNode(HTMLNode):
    def __init__(self, tag=None, value=None, props=None) -> None:
        super().__init__(tag, value, props=props)

    def to_html(self):
        print(repr(self))
        if not self.value:
            raise ValueError("LeafNode must have a value")
        elif not self.tag:
            print("not self.tag")
            return self.value
        else:
            print("self.to_html() = ", self.props_to_html())
            return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"HTMLNode({self.tag}, {self.value}, {self.props})"
