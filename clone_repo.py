import subprocess
from pathlib import Path
import uuid
from urllib.parse import urlparse
import database
import re
import file_classifier



database.create_repositories_table()
database.create_clone_attempts_table()
database.create_repository_files_metadata_table()

# repo_url = input("Enter the GitHub repository URL: ")


repositories_dir = Path("D:/ai-engineering-platform/repositories")
repositories_dir.mkdir(parents=True, exist_ok=True)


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
        owner_pattern = r'^[a-zA-Z0-9-]+$'
        repo_pattern = r'^[a-zA-Z0-9._-]+(\.git)?$'
        if not re.fullmatch(owner_pattern, repo_details[0]) or not re.fullmatch(repo_pattern, repo_details[1]):
            return (False, None)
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
        return (False, None, None, None, "Invalid GitHub repository URL")
    
    result = database.get_repo_record(normalized_url)
    
    if result is None:
        repo_id = str(uuid.uuid4())
        destination_path = str(repositories_dir / repo_id)
        database.enter_repo_record(repo_id, normalized_url, "CLONING", destination_path)
        
        current_status, error_message = process_repository(normalized_url, repo_id)
        create_clone_attempt_record(repo_id, current_status, error_message)
        if current_status == "READY":
            database.update_repo_status(repo_id, "READY")
            return (True, normalized_url, repo_id, "READY",error_message, destination_path)
        
        else:
            database.update_repo_status(repo_id, "FAILED")           
            return (False, normalized_url, repo_id, "FAILED", error_message, destination_path)
    
    else:
        existing_status = result[2]
        print(f"Repository already exists in the database with status: {existing_status}")
        if existing_status == "READY":
            return (True, normalized_url, result[0], "READY", None, result[3])
        elif existing_status == "FAILED":
            return (False, normalized_url, result[0], "FAILED", None, result[3])
        else:
            return (False, normalized_url, result[0], "CLONING", None, result[3])  # Still cloning

def clone_repository(normalized_url, destination_path):
    try:
        result = subprocess.run(["git", 
                                "clone", 
                                normalized_url, 
                                destination_path], 
                                capture_output=True, 
                                text=True)
        if result.returncode == 0:
            return (True,None) 
        else:
            return (False, result.stderr)
    except FileNotFoundError:
        return (False, "Git is not installed or not found in the system path")
    
def process_repository(normalized_url, repo_id):
    destination_path = str(repositories_dir / repo_id)
    validity, error_message = clone_repository(normalized_url, destination_path)
    if validity:
        return ("READY",None)
    else:
        return ("FAILED", error_message)

# response = get_or_create_repo_record(repo_url)
# print(response)
# database.check_record()  # Call the function to print all records in the database

def create_clone_attempt_record(repo_id, status, error_message=None):
    attempt_id = str(uuid.uuid4())
    returned_attempt_id = database.insert_clone_attempt(attempt_id, repo_id, status, error_message)
    
    return (True, returned_attempt_id)  # Return True and the attempt_id for reference
    
def retry_cloning(repo_id):
    result = database.get_repo_record_by_repo_id(repo_id)
    if result is None:
        print(f"No repository found with ID: {repo_id}")
        return (False, None, None, None, "Repository not found")
    
    if result[2] == "READY":
        print(f"Repository with ID: {repo_id} is already cloned and ready.")
        return (True, result[1], repo_id, "READY", None)
    
    if result[2] == "CLONING":
        
        print(f"Repository with ID: {repo_id} has unknown cloning status.")
        return (False, result[1], repo_id, "CLONING", "Repository cloning status is unknown.")
    
    if result[2] == "FAILED":
        print(f"Retrying cloning for repository with ID: {repo_id}")
        normalized_url = result[1]
        current_status, error_message = process_repository(normalized_url, repo_id)
        create_clone_attempt_record(repo_id, current_status, error_message)
        
        if current_status == "READY":
            database.update_repo_status(repo_id, "READY")
            return (True, normalized_url, repo_id, "READY", None)
        
        else:
            database.update_repo_status(repo_id, "FAILED")
            return (False, normalized_url, repo_id, "FAILED", error_message)
    
    
    
    
def main():
#     print(database.get_repo_record_by_repo_id(
#     '56b558b3-4a37-4b78-a263-3bed1ca14d61'
# ))

#     print(database.get_clone_attempts_by_repo_id(
#     '56b558b3-4a37-4b78-a263-3bed1ca14d61'
# ))
    # print(database.get_file_metadata_by_repo_id('f6a67586-73a6-4944-87c7-fbc6a73f4458'))
    repo_url = input("Enter the GitHub repository URL:")
    response = get_or_create_repo_record(repo_url)
    print(response)
    
    
    if response[3] == "READY":
        metadata = file_classifier.classify_files_in_repository(response[5])
        if metadata:
            for data in metadata:
                relative_path = data[0]
                format = data[1]
                category = data[2]
                database.insert_file_metadata(response[2], relative_path, format, category)
        else:
            print("No metadata to insert into the database.")
            
            
    if response[3] == "FAILED":
        retry = input("Do you want to retry cloning the repository? (yes/no): ")
        if retry.lower() == "yes":
            repo_id = response[2]
            retry_response = retry_cloning(repo_id)
            print(retry_response)        
if __name__ == "__main__":
    main()