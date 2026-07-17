import json
import os


GRAPH_PATH = "data/project_graph.json"


def load_graph():

    if not os.path.exists(GRAPH_PATH):

        return None


    with open(
        GRAPH_PATH,
        "r",
        encoding="utf-8"
    ) as file:

        return json.load(file)



def search_graph(keyword):

    graph = load_graph()

    if not graph:

        return []


    results = []


    keyword = keyword.lower()


    for file, data in graph["files"].items():

        for function in data["functions"]:

            if keyword in function.lower():

                results.append(
                    {
                        "file": file,
                        "type": "function",
                        "name": function
                    }
                )


        for cls in data["classes"]:

            if keyword in cls.lower():

                results.append(
                    {
                        "file": file,
                        "type": "class",
                        "name": cls
                    }
                )


    return results