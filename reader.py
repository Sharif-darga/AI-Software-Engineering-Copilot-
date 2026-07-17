import os


def read_file(file_path):

    try:

        with open(
            file_path,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as file:

            content = file.read()

        return content


    except Exception as e:

        print(
            f"Error reading {file_path}: {e}"
        )

        return None



def read_files(file_list):

    documents = []


    for file in file_list:

        content = read_file(file)


        if content:

            documents.append(
                {
                    "file_path": file,
                    "content": content
                }
            )


    return documents