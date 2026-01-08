import os
import subprocess

from google.genai import types

schema_run_python_file = types.FunctionDeclaration(
    name="run_python_file",
    description="Executes a Python file and returns its output.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the Python file to execute. For example, 'main.py'.",
            ),
            "args": types.Schema(
                type=types.Type.ARRAY,
                items=types.Schema(type=types.Type.STRING),
                description="A list of arguments to pass to the Python script.",
                nullable=True,
            ),
        },
        required=["file_path"],
    ),
)


def run_python_file(working_directory, file_path, args=None):
    path_to_directory = os.path.abspath(working_directory)
    full_directory = os.path.join(path_to_directory, file_path)
    full_directory = os.path.normpath(full_directory)
    # Will be True or False
    valid_target_dir = (
        os.path.commonpath([path_to_directory, full_directory]) == path_to_directory
    )
    if not valid_target_dir:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    if not os.path.isfile(full_directory):
        return f'Error: "{file_path}" does not exist'
    if not full_directory.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file:'
    command = ["python", full_directory]
    if args:
        command.extend(args)
    try:
        result = subprocess.run(
            command,
            cwd=working_directory,
            text=True,
            timeout=30,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        if result.returncode != 0:
            return f"Process exited with code {result.returncode}"
        if result.stdout == "" and result.stderr == "":
            return "No output produced"
        return f"STDOUT: {result.stdout}\nSTDERR: {result.stderr}"
    except subprocess.CalledProcessError as e:
        return f"Error: executing python file {e}"
