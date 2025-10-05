import os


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
        return f"Error during writing the file: {e}"
