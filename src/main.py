from textnode import TextNode, TextType


def main():
    dummynode = TextNode("testtext des dummys", TextType.LINK, "teds")
    print(dummynode)


if __name__ == "__main__":
    main()
