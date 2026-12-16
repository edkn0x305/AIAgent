import os
from config import MAX_CHARS

def get_file_content(working_directory: str, file_path: str) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(
            os.path.join(absolute_working_directory, file_path)
        )

        if os.path.commonpath([absolute_working_directory, target_file_path]) != absolute_working_directory:
            return f'Error: Cannot read "{file_path}" as it is outside the permitted working directory'

        if not os.path.isfile(target_file_path):
            return f'Error: File not found or is not a regular file: "{file_path}"'

        with open(target_file_path, "r", encoding="utf-8") as file:
            content = file.read(MAX_CHARS)
            if file.read(1):
                content += f'[...File "{file_path}" truncated at {MAX_CHARS} characters]'
                    
        return content
    
        
    except Exception as exc:
        return f"Error: {exc}"