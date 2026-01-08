import os

from google.genai import types

schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Writes content to a specified file. This will overwrite the file if it already exists.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the file you want to write to. For example, 'new_file.py'.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The content to write to the file.",
            ),
        },
        required=["file_path", "content"],
    ),
)


def write_file(working_directory, file_path, content):
    path_to_directory = os.path.abspath(working_directory)
    full_directory = os.path.join(path_to_directory, file_path)
    full_directory = os.path.normpath(full_directory)
    # Will be True or False
    valid_target_dir = (
        os.path.commonpath([path_to_directory, full_directory]) == path_to_directory
    )
    if not valid_target_dir:
        return f'Error: Cannot list "{file_path}" as it is outside the permitted working directory'
    if os.path.isdir(full_directory):
        return f'Error: Cannot write to "{file_path}" as it is a directory'
    try:
        os.makedirs(os.path.dirname(full_directory), exist_ok=True)
        with open(full_directory, "w") as file:
            file.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f'Error: Failed to write to "{file_path}": {str(e)}'
