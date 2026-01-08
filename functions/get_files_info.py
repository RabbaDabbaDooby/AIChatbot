import os

from google.genai import types

schema_get_files_info = types.FunctionDeclaration(
    name="get_files_info",
    description="Lists files and directories at a given path. Provides file size and directory status.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "directory": types.Schema(
                type=types.Type.STRING,
                description="The path to the directory you want to list. For example, '.' for the current directory.",
            ),
        },
        required=["directory"],
    ),
)


def get_files_info(working_directory, directory="."):
    path_to_directory = os.path.abspath(working_directory)
    full_directory = os.path.join(path_to_directory, directory)
    full_directory = os.path.normpath(full_directory)
    # Will be True or False
    valid_target_dir = (
        os.path.commonpath([path_to_directory, full_directory]) == path_to_directory
    )
    if not valid_target_dir:
        return f'Error: Cannot list "{directory}" as it is outside the permitted working directory'
    if not os.path.isdir(full_directory):
        return f'Error: "{directory}" is not a directory'

    files_info = []
    for item in os.listdir(full_directory):
        item_path = os.path.join(full_directory, item)
        try:
            file_size = os.path.getsize(item_path)
            is_directory = os.path.isdir(item_path)
            files_info.append(
                f"- {item}: file_size={file_size} bytes is_dir={is_directory}"
            )
        except OSError as e:
            files_info.append(f"- {item}: Error accessing file - {e}")

    return "\n".join(files_info)
