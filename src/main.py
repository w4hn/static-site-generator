from static_copy import copy_to_dir
from generate_page import generate_page

page_destination = "./public/index.html"
page_source = "./content/index.md"
page_template = "./template.html"

source = "./static"
destination = "./public"


def main():
    copy_to_dir(source, destination)
    generate_page(page_source, page_template, page_destination)


if __name__ == "__main__":
    main()
