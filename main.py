from github import Github

# Authentication is defined via github.Auth
from github import Auth
import os
from dotenv import load_dotenv

load_dotenv()
auth_token = os.getenv("auth_token")

# using an access token for authentication
auth = Auth.Token(auth_token)

# Public Web API    
g = Github(auth=auth)

# Access repo
repo = g.get_repo("RAHULGIT99/lyzrai--assignment")   # example: "rahulvalavoju/myproject"

# List all open pull requests
pulls = repo.get_pulls(state='open', sort='created')


print(pulls)
print()

for pr in pulls:
    print(f"PR #{pr.number} - {pr.title}")
    print(f"Created by: {pr.user.login}")
    print(f"URL: {pr.html_url}")
    print("-" * 40)
