import os
import database
from pathlib import Path

ignored_directories = {
    ".git",
    "node_modules",
    "__pycache__"
}
# database.check_record()

def scan_repository(repository_path):
    repository_root = Path(repository_path)
    if not repository_root.exists():
        raise FileNotFoundError("Repository directory does not exist")

    if not repository_root.is_dir():
        raise NotADirectoryError("Provided path is not a directory")
    relative_paths = []
    for root, dirs, files in os.walk(repository_root):
        dirs[:] = [d for d in dirs if d not in ignored_directories]
        
        
        for filename in files:
            file_path = Path(root) / filename
            relative_path = file_path.relative_to(repository_root)
            relative_paths.append(relative_path)
            
    return relative_paths

# print(scan_repository('D:\\ai-engineering-platform\\repositories\\ff35b2ba-02a7-450e-a779-ee34ed3c45cb'))

if __name__ == "__main__":
    repo_path = input("Enter the path to the repository: ")
    try:
        files = scan_repository(repo_path)
        print("Files in the repository:")
        for file in files:
            print(file)
    except Exception as e:
        print(f"Error: {e}")