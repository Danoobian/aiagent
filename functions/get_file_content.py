import os
from google.genai import types

from config import MAX_CHARS


def get_file_content(working_directory, file_path):
    abs_working_path = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(abs_working_path, file_path))
    if os.path.commonpath([abs_working_path, target_file]) != abs_working_path:
        return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'
    elif not os.path.isfile(target_file):
        return f'Error: File not found or is not a regular file: "{file_path}"'

    try:
        with open(target_file, "r") as f:
            file_contents_string = f.read(MAX_CHARS)
        if os.path.getsize(target_file) > MAX_CHARS:
            return (
                file_contents_string
                + f"[...File {file_path} truncated at {MAX_CHARS} characters]"
            )
        return file_contents_string
    except Exception as e:
        return f"Error: reading text file: {e}"


schema_get_file_content = types.FunctionDeclaration(
    name="get_file_content",
    description=f"Read the first {MAX_CHARS} from the specified text file, constrained to the working directory.",
    parameters=types.Schema(
        type=types.Type.OBJECT,
        properties={
            "file_path": types.Schema(
                type=types.Type.STRING,
                description="The path to the text file to read from, relative to the working directory. It is required.",
            ),
        },
        required=["file_path"],
    ),
)
