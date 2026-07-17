import json


def build_graph(
    code_structure,
    dependencies
):

    graph = {
        "files": {},
        "dependencies": []
    }


    # Add classes/functions

    for item in code_structure:

        file = item["file"]


        if file not in graph["files"]:

            graph["files"][file] = {
                "classes": [],
                "functions": []
            }


        if item["type"] == "class":

            graph["files"][file]["classes"].append(
                item["name"]
            )


        elif item["type"] == "function":

            graph["files"][file]["functions"].append(
                item["name"]
            )


    # Add imports

    for dep in dependencies:

        graph["dependencies"].append(
            {
                "file": dep["file"],
                "imports": dep["module"]
            }
        )


    return graph



def save_graph(graph):

    with open(
        "data/project_graph.json",
        "w",
        encoding="utf-8"
    ) as file:

        json.dump(
            graph,
            file,
            indent=4
        )


    print(
        "Knowledge graph saved!"
    )