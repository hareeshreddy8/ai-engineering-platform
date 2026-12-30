import database
from pathlib import Path

def extract_file_content(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except(OSError, UnicodeDecodeError) as e:
        print(f"Error reading file {file_path}: {e}")
        return None

print(extract_file_content("scanner_test/src/mani.py"))

def extract_repository_content(repo_id, repo_path):
    supported_text_formats = {
    "py",
    "md",
    "txt",
    "json",
    "yaml",
    "yml",
    "html",
    "css",
    "js"
}
    max_file_size = 1_000_000
    repo_details = database.get_repository_files_metadata(repo_id)
    
    extracted_contents = {}
    for relative_path, file_format, category in repo_details:
        if file_format in supported_text_formats:
            file_path = Path(repo_path) / relative_path
            content = None
            try:
                if file_path.stat().st_size <= max_file_size:
                    content = extract_file_content(file_path)
            except OSError as e:
                print(e)
            if content is not None:
                print(f"Content of {relative_path}:\n{content}\n")
                extracted_contents[relative_path] = content
            else:
                print(f"Failed to extract content from {relative_path}.")
        
        else:
            print(f"Skipping {relative_path} due to unsupported format: {file_format}")
            
    return extracted_contents