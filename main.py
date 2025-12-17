from github_api import get_github_data
from pdf_generator import create_pdf

def main():
    username = input("Enter GitHub username: ")
    repo_data, error = get_github_data(username)

    if error:
        print(error)
    else:
        print(f"\n{username} has {len(repo_data)} repositories.")
        for repo in repo_data:
            print(f"Repo: {repo['repo_name']} | Commits: {repo['commit_count']} | Last Commit: {repo['last_commit_date']}")

        pdf_file = create_pdf(username, repo_data)
        print(f"\nPDF report generated: {pdf_file}")

if __name__ == "__main__":
    main()

