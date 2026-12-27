import repository_scanner
from pathlib import Path

def classify_files_in_repository(repo_path):
    try:
        relative_paths = repository_scanner.scan_repository(repo_path)
        print("Files in the repository:")
        metadata_list = []
        for relative_path in relative_paths:
            print(relative_path)
            file_format = classify_file_format(relative_path)
            category = classify_file_category(relative_path)
            # print(f"File: {relative_path}, Format: {file_format}, Category: {category}")
            metadata_list.append((str(relative_path), file_format, category))
            # print(metadata_list)
        return metadata_list
    except Exception as e:
        print(f"Error: {e}")
        return None

def classify_file_format(relative_path):
    if relative_path.suffix:
        return relative_path.suffix[1:]  # Remove the dot from the suffix
    return "unknown"

def classify_file_category(relative_path):
    parts = relative_path.parts
    if parts and parts[0] == "src":
        return "source_code"
    if parts and parts[0] == "tests":
        return "test_code"
    if parts and parts[0] == "docs":
        return "documentation"
    
    if len(parts) == 1:
        if relative_path.suffix in {".md", ".txt"}:
            return "documentation"
        if relative_path.suffix in {".py", ".js", ".java", ".cpp"}:
            return "source_code"
    return "unknown"

    
if __name__ == "__main__":
    repo_path = "D:\\ai-engineering-platform\\scanner_test"

    metadata = classify_files_in_repository(repo_path)
    print("\nFinal metadata:")
    print(metadata)