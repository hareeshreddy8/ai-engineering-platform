import subprocess
from pathlib import Path
import uuid


repo_url = "https://github.com/octocat/Hello-World.git"
repo_id = str(uuid.uuid4())

repositories_dir = Path("D:/ai-engineering-platform/repositories")
repositories_dir.mkdir(parents=True, exist_ok=True)

destination_path = repositories_dir / repo_id

def process_url(repo_url):
    scheme = repo_url.split("://",1)
    
    if len(scheme) != 2 or scheme[0] != "https":
        return (False, None)
    
    host = scheme[1].split("/",1)
    
    if len(host) != 2 or host[0] != "github.com" or host[1] == "":
        return (False, None)
    
    repo_details = host[1].split("/")
    if len(repo_details) != 2 or repo_details[0] == "" or repo_details[1] == "":
        return (False, None)
    
    owner = repo_details[0].lower()
    repo_name = repo_details[1].lower()
    if repo_name.endswith(".git"):
        repo_name = repo_name[:-4]  # Remove the .git suffix
        
    if repo_name == "":
        return (False, None)
    
    return (True, f"https://github.com/{owner}/{repo_name}")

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