from extract_title import extract_title
from markdown_to_html import markdown_to_html
import os


def adder(line, thing_to_replace, thing_to_add):
    my_list = line.split(thing_to_replace, 1)
    my_list.insert(1, thing_to_add)
    return "".join(my_list)


def generate_page(from_path, template, dest_path, basepath):
    print(f"Generating page {from_path} to {dest_path} using {template}")

    with open(from_path, "r") as f:
        markdown = f.read()

    with open(template, "r") as f:
        template_file = f.read()

    title = extract_title(markdown)
    html = markdown_to_html(markdown)
    template_lines = template_file.split("\n")

    line_list = []
    for line in template_lines:
        if "{{ Title }}" in line:
            new_line = adder(line, "{{ Title }}", title)
            line_list.append(new_line)
        elif "{{ Content }}" in line:
            new_line = adder(line, "{{ Content }}", html)
            line_list.append(new_line)
        # i'm probably going to have to run through the whole page each time for href and src
        elif 'href="/' in line:
            new_line = adder(line, 'href="/', f'href="{basepath}')
        elif 'src="/' in line:
            new_line = adder(line, 'src="/', f'src="{basepath}')
        else:
            line_list.append(line)
    foo = "\n".join(line_list)

    if not os.path.exists(os.path.dirname(dest_path)):
        os.makedirs(os.path.dirname(dest_path))

    with open(dest_path, "w") as f:
        f.write(foo)


if __name__ == "__main__":
    from_path = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/content/index.md"
    )
    template = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/template.html"
    )
    dest_path = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/public/index.html"
    )
    generate_page(from_path, template, dest_path, basepath="/")
