import os
import shutil


def get_abs_file_paths(source, destination):
    file_dir = os.path.dirname(__file__)
    root_dir = os.path.dirname(file_dir)
    destination_path = os.path.join(root_dir, destination)
    source_path = os.path.join(root_dir, source)
    return source_path, destination_path


# def map_dir(path, my_dict):
#     dir_list = os.listdir(path)
#     foo = os.path.basename(path)
#     my_dict[foo] = {}
#     for item in dir_list:
#         file_path = os.path.join(path, item)
#         if os.path.isfile(file_path):
#             my_dict[foo][item] = "is file"
#         elif os.path.isdir(file_path):
#             my_dict[foo] = map_dir(file_path, my_dict[foo])
#     return my_dict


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


def remove_dir(dir_path):
    if os.path.exists(dir_path):
        print(f"removing {dir_path}")
        shutil.rmtree(dir_path, ignore_errors=True)


def copy_my_garbage(source, destination, dir_map):
    for key in dir_map:
        new_destination = os.path.join(destination, key)
        source_path = os.path.join(source, key)
        if type(dir_map[key]) is not str:
            # print(f"make dirs{new_destination}")
            # os.mkdirs(new_destination)
            copy_my_garbage(source_path, new_destination, dir_map[key])
        else:
            if not os.path.exists(destination):
                os.makedirs(destination, exist_ok=True)
                print(f"make dirs{destination}")
            print(f"make file{new_destination}")
            shutil.copy2(source_path, new_destination)


def copy_static(source_dir, dest_dir):
    source_path, destination_path = get_abs_file_paths(source_dir, dest_dir)
    dir_map = map_dir_practice(source_path)
    remove_dir(destination_path)
    copy_my_garbage(source_path, destination_path, dir_map)


if __name__ == "__main__":
    copy_static("static", "public")
