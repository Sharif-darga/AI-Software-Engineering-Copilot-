from parser.scanner import scan_repository
from parser.code_analyzer import analyze_repository



files = scan_repository(
    "data/sample_project"
)


result = analyze_repository(files)



for item in result:

    print("----------------")

    print(
        "Type:",
        item["type"]
    )

    print(
        "Name:",
        item["name"]
    )

    print(
        "File:",
        item["file"]
    )

    print(
        "Line:",
        item["line"]
    )