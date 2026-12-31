import database
from pathlib import Path

def extract_file_content(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return (file.read(),None)
    except(OSError, UnicodeDecodeError) as e:
        print(f"Error reading file {file_path}: {e}")
        return (None,e)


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
    repo_details = database.get_file_metadata_by_repo_id(repo_id)
    
    extracted_contents = {}
    skipped_files = []
    failed_files = {}
    for relative_path, format, category in repo_details:
        
        file_path = Path(repo_path)/relative_path
        if format in supported_text_formats:
            
            try:
                if file_path.stat().st_size > max_file_size:
                    print(f"Skipping oversized file: {relative_path}")
                    skipped_files.append(relative_path)
                    continue
                if is_binary_file(file_path):
                    skipped_files.append(relative_path)
                    continue
                content, error = extract_file_content(file_path)
                if content is not None :
                    extracted_contents[relative_path] = content
                else:
                    failed_files[relative_path] = error
                    print(f"error while reading the file:{error}")
                    
            except OSError as e :
                failed_files[relative_path] = e
                print(e)
                continue
        else:
            skipped_files.append(relative_path)
            print(f"{relative_path} had a unsupported file format:{format}")
            
    return {
        "extracted_contents": extracted_contents,
        "skipped_files": skipped_files,
        "failed_files": failed_files
    }
    
def is_binary_file(file_path):
    
    with open(file_path, "rb") as sample:
        
        sample_data = sample.read(8192)
        
    return b"\x00" in sample_data
        