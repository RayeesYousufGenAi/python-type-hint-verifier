import ast
def check_type_annotations(code: str) -> dict:
    tree = ast.parse(code)
    missing = []
    for node in ast.walk(tree):
        if isinstance(node, ast.FunctionDef):
            if node.returns is None or any(a.annotation is None for a in node.args.args if a.arg != 'self'):
                missing.append(node.name)
    return {'fully_typed': len(missing) == 0, 'untyped_functions': missing}
