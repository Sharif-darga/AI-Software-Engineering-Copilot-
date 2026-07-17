from parser.scanner import scan_repository
from parser.reader import read_files
from parser.chunker import chunk_code

from rag.vectorstore import create_vectorstore



files = scan_repository(
    "data/sample_project"
)


documents = read_files(files)


chunks = chunk_code(
    documents
)


db = create_vectorstore(
    chunks
)


print(
    "Vector database created successfully!"
)