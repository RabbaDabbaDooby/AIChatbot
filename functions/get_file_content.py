import os

from google.genai import types

schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description="Reads the content of a specified file.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file you want to read. For example, 'main.py'.",
            ),
        },
        required=["file_path"],
    ),
)


def get_file_content(working_directory, file_path):
    path_to_directory = os.path.abspath(working_directory)
    full_directory = os.path.join(path_to_directory, file_path)
    full_directory = os.path.normpath(full_directory)
    # Will be True or False
    valid_target_dir = (
        os.path.commonpath([path_to_directory, full_directory]) == path_to_directory
    )
    if not valid_target_dir:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_directory):
        return f'Error: File not found or is not a regular file: "{file_path}"'
    try:
        MAX_CHARS = 10000
        with open(full_directory, "r") as f:
            file_content_string = f.read(MAX_CHARS + 1)
            if len(file_content_string) > MAX_CHARS:
                return (
                    file_content_string[:MAX_CHARS]
                    + f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                )
            return file_content_string
    except Exception as e:
        return f'Error: Failed to read file "{file_path}": {str(e)}'
    return None
