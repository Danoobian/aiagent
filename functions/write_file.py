import os
from google.genai import types


def write_file(working_directory, file_path, content):
    abs_working_path = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(abs_working_path, file_path))
    if os.path.commonpath([abs_working_path, target_file]) != abs_working_path:
        return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'

    try:
        with open(target_file, "w") as f:
            f.write(content)
            return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    except Exception as e:
        return f"Error: writing text file: {e}"


schema_write_file = types.FunctionDeclaration(
    name="write_file",
    description="Write a string to the specified text file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the text file to write to, relative to the working directory. It is required.",
            ),
            "content": types.Schema(
                type=types.Type.STRING,
                description="The string to write into text file. It is required.",
            ),
        },
        required=["file_path", "content"],
    ),
)
