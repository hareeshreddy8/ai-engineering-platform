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
nodes = []
def traverse(node, parent =None):
    
    if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)): 
        name = node.name
        current_parent = node.name
        type_name = type(node).__name__
        nodes.append({"name": name, "type": type_name, "parent": parent})
        print(f"Found {type_name}: {name}, Parent: {parent}")
    else:
        current_parent = parent
        
    for child in ast.iter_child_nodes(node):
        traverse(child, parent=current_parent)
        

            
traverse(tree)