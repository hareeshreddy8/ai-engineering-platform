import subprocess
from pathlib import Path
import uuid
from urllib.parse import urlparse
from database import check_record, create_table,enter_repo_record, get_repo_record, update_repo_status, check_record


create_table()

repo_url = input("Enter the GitHub repository URL: ")


repositories_dir = Path("D:/ai-engineering-platform/repositories")
repositories_dir.mkdir(parents=True, exist_ok=True)


parsed_url = urlparse(repo_url)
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
        return (False, None, None)
    
    result = get_repo_record(normalized_url)
    
    if result is None:
        repo_id = str(uuid.uuid4())
        destination_path = str(repositories_dir / repo_id)
        enter_repo_record(repo_id, normalized_url, "CLONING", destination_path)
        
        if process_repository(normalized_url, repo_id) == "READY":
            update_repo_status(repo_id, "READY")
            return (True, normalized_url, repo_id, "READY")
        
        else:
            update_repo_status(repo_id, "FAILED")           
            return (False, normalized_url, repo_id, "FAILED")
    
    else:
        status = result[2]
        print(f"Repository already exists in the database with status: {status}")
        if status == "READY":
            return (True, normalized_url, result[0], "READY")
        elif status == "FAILED":
            return (False, normalized_url, result[0], "FAILED")
        else:
            return (False, normalized_url, result[0], "CLONING")  # Still cloning

def clone_repository(normalized_url, destination_path):
    try:
        result = subprocess.run(["git", 
                                "clone", 
                                normalized_url, 
                                destination_path], 
                                capture_output=True, 
                                text=True)
        if result.returncode == 0:
            return True 
        else:
            return False
    except FileNotFoundError:
        return False 
    
def process_repository(normalized_url, repo_id):
    destination_path = str(repositories_dir / repo_id)
    if clone_repository(normalized_url, destination_path):
        return "READY"
    else:
        return "FAILED"
    
response = get_or_create_repo_record(repo_url)
print(response)
check_record()  # Call the function to print all records in the database