from rag.pipeline import process_repository



url = input(
    "Enter GitHub URL: "
)


process_repository(
    url
)