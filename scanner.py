import os


# Files we want to understand
SUPPORTED_EXTENSIONS = {
    ".py",
    ".js",
    ".jsx",
    ".ts",
    ".tsx",
    ".java",
    ".cpp",
    ".c",
    ".h",
    ".html",
    ".css",
    ".md",
    ".json"
}


# Folders we don't need
IGNORE_DIRS = {
    "venv",
    ".git",
    "node_modules",
    "__pycache__",
    "dist",
    "build",

    # Testing folders
    "tests",
    "test",
    "testing",

    # Documentation
    "docs",
    "doc",

    # Build/cache folders
    ".github",
    ".idea",
    ".vscode"
}



def scan_repository(path):

    print("Scanning:", path)

    files = []

    for root, directories, filenames in os.walk(path):

        # remove ignored folders
        directories[:] = [
            d for d in directories 
            if d not in IGNORE_DIRS
        ]


        for filename in filenames:

            extension = os.path.splitext(filename)[1]


            if extension in SUPPORTED_EXTENSIONS:

                full_path = os.path.join(
                    root,
                    filename
                )

                files.append(full_path)


    return files



if __name__ == "__main__":

    project_path = "data/sample_project"

    result = scan_repository(project_path)


    print("\nFiles Found:\n")


    for file in result:
        print(file)


    print("\nTotal files:", len(result))