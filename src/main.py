from recursive_copy import copy_static
from generate_pages_recursive import generate_pages_recursive
import sys


def main():
    basepath = sys.argv[-1] if len(sys.argv) == 2 else "/"
    copy_static("static", "public")
    template_path = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/template.html"
    )
    dir_path_content = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/content"
    )
    dest_dir_path = "/home/matt/workspace/github.com/mattk005/bootdev-static-site/docs"
    generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath)


if __name__ == "__main__":
    main()
