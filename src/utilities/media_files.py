import os


def list_animations():
    animation_names = []
    for file_name in os.listdir("user_media"):
        if file_name.endswith(".bin"):
            animation_names.append(file_name)
    return animation_names


def get_path(file_name):
    return "user_media/" + file_name