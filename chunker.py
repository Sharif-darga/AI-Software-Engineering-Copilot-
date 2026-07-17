def chunk_code(documents):

    chunks = []


    for doc in documents:

        content = doc["content"]

        file_path = doc["file_path"]


        lines = content.split("\n")


        chunk = {
            "file": file_path,
            "start_line": 1,
            "end_line": len(lines),
            "content": content
        }


        chunks.append(chunk)


    return chunks