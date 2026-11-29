class HTMLNode():
    def __init__(
            self,
            tag: None | str = None,
            value: None | str = None,
            children: None | list["HTMLNode"] = None,
            props: None | dict[str, str] = None
    ) -> None:

        self.tag = tag
        self.value = value
        self.children = children
        self.props = props

    def to_html(self):
        raise NotImplementedError()

    def props_to_html(self) -> str:
        if self.props is None:
            return ""
        props_html = ""
        for prop in self.props:
            props_html += f' {prop}="{self.props[prop]}"'
        return props_html

        return f' href="{self.props["href"]}" target="{self.props["target"]}"'

    def __repr__(self) -> str:
        return f"HTMLNode( tag = {self.tag} value = {self.value} children = {self.children} props = {self.props})"


class LeafNode(HTMLNode):
    def __init__(
            self,
            tag: None | str = None,
            value: None | str = None,
            props: None | dict[str, str] = None
    ) -> None:

        super().__init__(tag, value, None, props)

    def to_html(self) -> str:
        if self.value is None:
            raise ValueError("invalid HTML: no value")
        if self.tag is None:
            return self.value
        return f"<{self.tag}{self.props_to_html()}>{self.value}</{self.tag}>"

    def __repr__(self) -> str:
        return f"LeafNode( tag = {self.tag} value = {self.value} props = {self.props})"


class ParentNode(HTMLNode):
    def __init__(
            self,
            tag: str,
            children: list["HTMLNode"] | None = None,
            props: None | dict[str, str] = None
    ) -> None:
        super().__init__(tag, None, children, props)

    def to_html(self) -> str:
        if self.tag is None:
            raise ValueError("invalid HTML: no value")

        if self.children is None:
            raise ValueError("invalid HTML: ParentNode needs children")

        html: str = ""
        for child in self.children:
            html += f"{child.to_html()}"
        html = f"<{self.tag}{self.props_to_html()}>{html}</{self.tag}>"
        return html
