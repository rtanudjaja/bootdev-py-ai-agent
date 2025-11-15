import os

def get_files_info(working_directory, directory="."):
    answer = ""
    if(directory == "."):
        answer = f'Result for current directory:'
    else:
        answer = f'Result for \'{directory}\' directory:'
    
    target_directory = os.path.join(working_directory, directory)
    # If the absolute path to the directory is outside the working_directory, return a string error message
    absolute_path_dir = os.path.abspath(target_directory)
    absolute_path_working_dir = os.path.abspath(working_directory)

    if(absolute_path_dir.startswith(absolute_path_working_dir) == False):
        answer += f'\nError: Cannot list "{directory}" as it is outside the permitted working directory'
        return answer
        
    if(os.path.isdir(absolute_path_dir) == False):
        answer += f'\nError: "{directory}" is not a directory'
        return answer
    
    for file in os.listdir(absolute_path_dir):
        file_size_bytes = os.path.getsize(os.path.join(absolute_path_dir, file))
        file_is_dir = os.path.isdir(os.path.join(absolute_path_dir, file))
        answer += f'\n - {file}: file_size={file_size_bytes} bytes, is_dir={file_is_dir}'
    return answer