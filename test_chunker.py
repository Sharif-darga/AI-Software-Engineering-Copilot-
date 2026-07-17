from parser.scanner import scan_repository
from parser.reader import read_files
from parser.chunker import chunk_code


files = scan_repository(
    "data/sample_project"
)


documents = read_files(files)


chunks = chunk_code(documents)


for chunk in chunks:

    print("\n----------------")

    print(
        "FILE:",
        chunk["file"]
    )

    print(
        "LINES:",
        chunk["start_line"],
        "-",
        chunk["end_line"]
    )


    print(
        chunk["content"]
    )