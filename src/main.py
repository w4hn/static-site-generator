from static_copy import copy_to_dir
from generate_page import generate_pages_recursive

page_destination = "./public"
page_source = "./content"
page_template = "./template.html"

source = "./static"
destination = "./public"


def main():
    copy_to_dir(source, destination)
    generate_pages_recursive(page_source, page_template, page_destination)


if __name__ == "__main__":
    main()
