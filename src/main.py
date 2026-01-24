from textnode import TextNode


def main():
    foo = TextNode("This is some anchor text", "link", "https://www.boot.dev")
    print(foo.text_type)


if __name__ == "__main__":
    main()
