import os
from blocks_markdown import markdown_to_html_node, extract_title


def generate_page(from_path: str, template_path: str, dest_path: str) -> None:
    print(
        f"Generating page from {from_path} to {dest_path} using {template_path}"
    )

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
    print(new_content)
    with open(dest_path_abs, "w") as f:
        f.write(new_content)
