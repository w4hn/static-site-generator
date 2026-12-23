from static_copy import copy_to_dir

destination = "./public"
source = "./static"


def main():
    copy_to_dir(source, destination)


if __name__ == "__main__":
    main()
