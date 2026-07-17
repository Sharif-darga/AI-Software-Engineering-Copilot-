import ast
import os


def analyze_python_file(file_path):

    with open(
        file_path,
        "r",
        encoding="utf-8",
        errors="ignore"
    ) as file:

        code = file.read()


    try:
        tree = ast.parse(code)

    except Exception:

        return []


    results = []


    for node in ast.walk(tree):

        # Find classes
        if isinstance(node, ast.ClassDef):

            results.append(
                {
                    "type": "class",
                    "name": node.name,
                    "file": file_path,
                    "line": node.lineno,
                    "description":
                    f"Class {node.name}"
                }
            )


        # Find functions
        elif isinstance(node, ast.FunctionDef):

            results.append(
                {
                    "type": "function",
                    "name": node.name,
                    "file": file_path,
                    "line": node.lineno,
                    "description":
                    f"Function {node.name}"
                }
            )


    return results



def analyze_repository(files):

    analysis = []


    for file in files:

        extension = os.path.splitext(file)[1]


        if extension == ".py":

            data = analyze_python_file(file)

            analysis.extend(data)


    return analysis