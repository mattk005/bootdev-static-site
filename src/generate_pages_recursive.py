from re import split
from generate_page import generate_page
import os
import shutil


def map_dir_practice(path):
    dir_list = os.listdir(path)
    my_dict = {}
    for item in dir_list:
        file_path = os.path.join(path, item)
        if os.path.isfile(file_path):
            my_dict[item] = "is file"
        elif os.path.isdir(file_path):
            my_dict[item] = map_dir_practice(file_path)
    return my_dict


def change_extension(path, new_extension="html"):
    # this sholdn't expload anyhting that's not a .md file but whatever
    if ".md" not in path:
        return path
    split_path = path.split(".")
    del split_path[-1]
    split_path.append(new_extension)
    new_path = ".".join(split_path)
    return new_path


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    dir_map = map_dir_practice(dir_path_content)
    for key in dir_map:
        new_destination = os.path.join(dest_dir_path, key)
        if ".md" in new_destination[-3:]:
            new_destination = change_extension(os.path.join(dest_dir_path, key))
        source_path = os.path.join(dir_path_content, key)
        if type(dir_map[key]) is not str:
            # print(f"make dirs{new_destination}")
            # os.mkdirs(new_destination)
            generate_pages_recursive(
                source_path, template_path, new_destination, basepath
            )
        else:
            if not os.path.exists(dest_dir_path):
                # os.makedirs(dest_dir_path, exist_ok=True)
                print(f"make dirs{dest_dir_path}")
            if os.path.isfile(source_path):
                generate_page(source_path, template_path, new_destination, basepath)
                print(f"make file{dest_dir_path}")


if __name__ == "__main__":
    template_path = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/template.html"
    )
    dest_dir_path = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/public"
    )
    dir_path_content = (
        "/home/matt/workspace/github.com/mattk005/bootdev-static-site/content"
    )
    generate_pages_recursive(
        dir_path_content, template_path, dest_dir_path, basepath="/"
    )
