import subprocess
# r = subprocess.run(["git", "version"], capture_output=True, text=True)
# print(r.returncode)
# print(r.stdout)
# print(r.stderr)
result = subprocess.run(["git", 
                         "clone", 
                         "https://github.com/octocat/Hello-World.git", 
                         "D:\\ai-engineering-platform\\repositories\\hello-world"], 
                        capture_output=True, 
                        text=True)
print(result.returncode)
print(result.stdout)
print(result.stderr)