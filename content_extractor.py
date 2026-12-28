def extract_file_content(file_path):
    try:
        with open(file_path, "r", encoding="utf-8") as file:
            return file.read()
    except(OSError, UnicodeDecodeError) as e:
        print(f"Error reading file {file_path}: {e}")
        return None

print(extract_file_content("scanner_test/src/mani.py"))