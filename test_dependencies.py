from parser.scanner import scan_repository
from parser.dependency_analyzer import analyze_repository_dependencies



files = scan_repository(
    "data/repository"
)


dependencies = analyze_repository_dependencies(
    files
)


for dep in dependencies:

    print("----------------")

    print(
        "File:",
        dep["file"]
    )

    print(
        "Type:",
        dep["type"]
    )

    print(
        "Module:",
        dep["module"]
    )