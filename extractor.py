import ast

TARGET_FUNCTION = "on_submit"

def extract_on_submit_calls(file_path):
    with open(file_path, "r", encoding="utf-8") as f:
        tree = ast.parse(f.read())

    calls = []

    class Visitor(ast.NodeVisitor):
        def visit_FunctionDef(self, node):
            if node.name == TARGET_FUNCTION:
                for stmt in node.body:
                    for sub in ast.walk(stmt):
                        if isinstance(sub, ast.Call):
                            if isinstance(sub.func, ast.Attribute):
                                calls.append(sub.func.attr)
                            elif isinstance(sub.func, ast.Name):
                                calls.append(sub.func.id)

    Visitor().visit(tree)
    return calls
