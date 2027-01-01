import ast

source_code = """
class UserManager:
    def authenticate(self):
        pass

    def logout(self):
        pass

def create_user():
    pass
"""

tree = ast.parse(source_code)

print(ast.dump(tree, indent=4))
