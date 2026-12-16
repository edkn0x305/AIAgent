import os
import subprocess
import sys

def run_python_file(
    working_directory: str, file_path: str, args: list[str] | None = None
) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(
            os.path.join(absolute_working_directory, file_path)
        )

        if os.path.commonpath([absolute_working_directory, target_file_path]) != absolute_working_directory:
            return f'Error: Cannot execute "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: "{file_path}" does not exist or is not a regular file'

        if not target_file_path.endswith(".py"):
            return f'Error: "{file_path}" is not a Python file'

        command = [sys.executable, target_file_path]
        if args:
            command.extend(args)

        result = subprocess.run(
            command,
            cwd=absolute_working_directory,
            capture_output=True,
            text=True,
            timeout=30,
        )

        output_parts = []

        if result.returncode != 0:
            output_parts.append(f"Process exited with code {result.returncode}")

        if result.stdout:
            output_parts.append(f"STDOUT: {result.stdout.strip()}")

        if result.stderr:
            output_parts.append(f"STDERR: {result.stderr.strip()}")

        if not output_parts:
            return "No output produced"

        return "\n".join(output_parts)

    except Exception as e:
        return f"Error: executing Python file: {e}"