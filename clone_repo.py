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
    
    try :
        if parsed_url.port is not None and parsed_url.port != 443:
            return (False, None)
    except ValueError:
        return (False, None)
    
    if parsed_url.hostname != "github.com":
        return (False, None)

    if parsed_url.path:
        if parsed_url.path.endswith("/"):
            if len(parsed_url.path) > 1 and parsed_url.path[-2] == "/":
                return (False, None)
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


def get_or_create_repo_record(repo_url):
    validity, normalized_url = process_url(repo_url)
    if not validity:
        return (False, None)
    if validity:
        #if normalized_url in repo_records:
        #repo_id = repo_records[normalized_url]
        #else:
        repo_id = str(uuid.uuid4())
        return (True, repo_id)
    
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