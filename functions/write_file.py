import os

def write_file(working_directory: str, file_path: str, content: str) -> str:
    try:
        absolute_working_directory = os.path.abspath(working_directory)
        target_file_path = os.path.normpath(
            os.path.join(absolute_working_directory, file_path)
        )

        if os.path.commonpath([absolute_working_directory, target_file_path]) != absolute_working_directory:
            return f'Error: Cannot write to "{file_path}" as it is outside the permitted working directory'
        
        if os.path.isdir(target_file_path):
            return f'Error: Cannot write to "{file_path}" as it is a directory'

        os.makedirs(os.path.dirname(target_file_path), exist_ok=True)

        with open(target_file_path, "w", encoding="utf-8") as file:
            file.write(content)

        return f'Successfully wrote to "{file_path}" ({len(content)} characters written)'
    
    except Exception as exc:
        return f"Error: {exc}"