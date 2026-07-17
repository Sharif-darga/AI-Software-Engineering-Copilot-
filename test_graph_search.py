from parser.graph_retriever import search_graph


result = search_graph(
    "request"
)


for item in result:

    print(item)