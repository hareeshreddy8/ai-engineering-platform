import os 
from pathlib import Path
ignored_directories = {
    ".git",
    "node_modules",
    "__pycache__"
}
repository_root = Path("D:/ai-engineering-platform/scanner_test")
for root, dirs, files in os.walk("D:/ai-engineering-platform/scanner_test"):
    dirs[:] = [d for d in dirs if d not in ignored_directories]
    
    print("ROOT:", root)
    print("DIRECTORIES:", dirs)
    for filename in files:
        file_path = Path(root) / filename
        relative_path = file_path.relative_to(repository_root)

        print("FILE PATH:", file_path)
        print("RELATIVE PATH:", relative_path)
    print("FILES:", files)
    print("-" * 40)