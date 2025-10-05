import os
from os.path import exists
import subprocess


def run_python_file(working_directory, file_path, args=[]):
    abs_working_path = os.path.abspath(working_directory)
    target_file = os.path.abspath(os.path.join(abs_working_path, file_path))
    if os.path.commonpath([abs_working_path, target_file]) != abs_working_path:
        return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'
    elif not os.path.exists(target_file):
        return f'Error: File "{file_path}" not found.'
    elif not target_file.endswith(".py"):
        return f'Error: "{file_path}" is not a Python file.'

    try:
        cmd_to_run = ["python3", file_path]
        cmd_to_run.extend(args)
        completed_process = subprocess.run(
            cmd_to_run, timeout=30, capture_output=True, cwd=abs_working_path
        )
        return f"STDOUT: {completed_process.stdout}\nSTDERR: {completed_process.stderr}"
    except Exception as e:
        return f"Error: executing Python file: {e}"
