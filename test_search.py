from rag.retriever import search_code


results = search_code(
    "Database class"
)


print("\nResults Found:", len(results))


for doc in results:

    print("\n----------------")
    print(doc.metadata)
    print(doc.page_content)