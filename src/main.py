import sys
from static_copy import copy_to_dir
from generate_page import generate_pages_recursive

page_destination = "./docs"
page_source = "./content"
page_template = "./template.html"

source = "./static"
destination = "./docs"


def main():
    try:
        basepath = sys.argv[1]
    except:
        basepath = "/"

    print(basepath)
    copy_to_dir(source, destination)
    generate_pages_recursive(page_source, page_template, page_destination, basepath)


if __name__ == "__main__":
    main()
