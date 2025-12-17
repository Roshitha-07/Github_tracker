import requests

def get_github_data(username):
    base_url = f"https://api.github.com/users/{username}/repos"
    repos_response = requests.get(base_url)
    
    if repos_response.status_code != 200:
        return None, f"Error: User '{username}' not found!"

    repos = repos_response.json()
    data = []

    for repo in repos:
        repo_name = repo["name"]
        commits_url = f"https://api.github.com/repos/{username}/{repo_name}/commits"
        commits_response = requests.get(commits_url)

        if commits_response.status_code == 200:
            commits = commits_response.json()
            commit_count = len(commits)
            last_commit_date = commits[0]['commit']['author']['date'] if commit_count > 0 else "No commits"
        else:
            commit_count = 0
            last_commit_date = "No data"

        data.append({
            "repo_name": repo_name,
            "commit_count": commit_count,
            "last_commit_date": last_commit_date
        })

    return data, None
