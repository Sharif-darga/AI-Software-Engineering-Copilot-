from parser.scanner import scan_repository

from parser.code_analyzer import analyze_repository

from parser.dependency_analyzer import analyze_repository_dependencies

from parser.knowledge_graph import build_graph, save_graph



files = scan_repository(
    "data/repository"
)


structure = analyze_repository(
    files
)


dependencies = analyze_repository_dependencies(
    files
)


graph = build_graph(
    structure,
    dependencies
)


save_graph(
    graph
)
