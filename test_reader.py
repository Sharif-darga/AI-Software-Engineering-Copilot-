from parser.scanner import scan_repository
from parser.reader import read_files


files = scan_repository(
    "data/sample_project"
)


documents = read_files(files)


for doc in documents:

    print("\nFILE:")
    print(doc["file_path"])

    print("\nCONTENT:")
    print(doc["content"])