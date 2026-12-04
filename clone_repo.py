import subprocess
from pathlib import Path
import uuid
from urllib.parse import urlparse


repo_url = "https://github.com/octocat/Hello-World.git"
repo_id = str(uuid.uuid4())

repositories_dir = Path("D:/ai-engineering-platform/repositories")
repositories_dir.mkdir(parents=True, exist_ok=True)

destination_path = repositories_dir / repo_id
parsed_url = urlparse("https://github.com/OpenAI/Project.git")
print(parsed_url.scheme)
print(parsed_url.netloc)
print(parsed_url.hostname)
print(parsed_url.path)

def process_url(repo_url):
    parsed_url = urlparse(repo_url)
    scheme = parsed_url.scheme
    if  scheme != "https":
        return (False, None)
    
    if parsed_url.hostname != "github.com":
        return (False, None)

    if parsed_url.path:
        repo_details = parsed_url.path.strip("/").split("/")
        if len(repo_details) != 2 or repo_details[0] == "" or repo_details[1] == "":
            return (False, None)
    
        owner = repo_details[0].lower()
        repo_name = repo_details[1].lower()
        if repo_name.endswith(".git"):
            repo_name = repo_name[:-4]  # Remove the .git suffix
            
        if repo_name == "":
            return (False, None)
        
    else:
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