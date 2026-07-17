import ast
import os


def analyze_dependencies(file_path):

    dependencies = []


    try:

        with open(
            file_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            code = file.read()


        tree = ast.parse(code)


    except Exception:

        return []


    for node in ast.walk(tree):

        # import xyz

        if isinstance(node, ast.Import):

            for name in node.names:

                dependencies.append(
                    {
                        "file": file_path,
                        "type": "import",
                        "module": name.name
                    }
                )


        # from xyz import abc

        elif isinstance(node, ast.ImportFrom):

            if node.module:

                dependencies.append(
                    {
                        "file": file_path,
                        "type": "from_import",
                        "module": node.module
                    }
                )


    return dependencies



def analyze_repository_dependencies(files):

    all_dependencies = []


    for file in files:

        if file.endswith(".py"):

            result = analyze_dependencies(file)

            all_dependencies.extend(result)


    return all_dependencies