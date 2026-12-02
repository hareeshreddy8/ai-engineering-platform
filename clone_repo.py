import subprocess
from pathlib import Path
import uuid


repo_url = "https://github.com/octocat/Hello-World.git"
repo_id = str(uuid.uuid4())

repositories_dir = Path("D:/ai-engineering-platform/repositories")
repositories_dir.mkdir(parents=True, exist_ok=True)

destination_path = repositories_dir / repo_id
def clone_repository(repo_url, destination_path):
    try:
        result = subprocess.run(["git", 
                                "clone", 
                                repo_url, 
                                destination_path], 
                                capture_output=True, 
                                text=True)
        if result.returncode == 0:
            return True 
        else:
            return False
    except FileNotFoundError:
        return False 
    
def process_repository(repo_url, repo_id):
    destination_path = repositories_dir / repo_id
    if clone_repository(repo_url, destination_path):
        return "READY"
    else:
        return "FAILED"