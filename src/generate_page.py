import os
from blocks_markdown import markdown_to_html_node, extract_title


def generate_page(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:

    from_path_abs = os.path.abspath(from_path)
    template_path_abs = os.path.abspath(template_path)
    dest_path_abs = os.path.abspath(dest_path)

    with open(from_path_abs, "r") as f:
        content = f.read()
    with open(template_path_abs, "r") as f:
        template = f.read()
    node = markdown_to_html_node(content)
    html_content = node.to_html()
    title = extract_title(content)
    new_content = template.replace("{{ Title }}", title)
    new_content = new_content.replace("{{ Content }}", html_content)
    new_content = new_content.replace('href="/', f'href="{basepath}')
    new_content = new_content.replace('src="/', f'src="{basepath}')
    with open(dest_path_abs, "w") as f:
        f.write(new_content)


def generate_pages_recursive(from_path: str, template_path: str, dest_path: str, basepath: str) -> None:
    from_path_abs = os.path.abspath(from_path)
    dest_path_abs = os.path.abspath(dest_path)

    files = os.listdir(from_path_abs)
    for file in files:
        new_source_path = os.path.join(from_path_abs, file)

        if os.path.isdir(os.path.join(new_source_path)):
            new_dest_path = os.path.join(dest_path_abs, file)
            os.mkdir(new_dest_path)
            generate_pages_recursive(new_source_path, template_path, new_dest_path, basepath)
        elif file.endswith(".md"):
            file = file.replace(".md", ".html")
            new_dest_path = os.path.join(dest_path_abs, file)
            generate_page(new_source_path, template_path, new_dest_path, basepath)
        else:
            raise ValueError("invalid filetype: not a markdown file")
