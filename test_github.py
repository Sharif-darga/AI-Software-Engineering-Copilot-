from github.github_loader import clone_repository


repo = "https://github.com/psf/requests"

location = "data/github_repo"


clone_repository(
    repo,
    location
)


print("Done")