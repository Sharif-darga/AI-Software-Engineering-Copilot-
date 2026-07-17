from rag.retriever import search_code
from rag.llm import get_llm
from core.prompts import COPILOT_PROMPT
from parser.graph_retriever import search_graph


question = input(
    "Ask about your code: "
)


documents = search_code(
    question
)


context = ""


for doc in documents:

    context += f"""

FILE:
{doc.metadata.get('file')}

LINES:
{doc.metadata.get('start_line')}
-
{doc.metadata.get('end_line')}


CODE:

{doc.page_content}

"""
    # 4. Add Knowledge Graph information

graph_context = search_graph(question)


context += "\n\nCODE STRUCTURE:\n"


for item in graph_context:

    context += str(item)



prompt = COPILOT_PROMPT.format(
    context=context,
    question=question
)



llm = get_llm()


answer = llm.invoke(
    prompt
)


print("\nAI RESPONSE:\n")

print(answer)