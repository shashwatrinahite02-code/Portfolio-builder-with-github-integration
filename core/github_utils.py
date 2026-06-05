import requests
from .models import Repository, UserProfile

def fetch_github_repos(user_profile):
    username = user_profile.github_username
    url = f"https://api.github.com/users/{username}/repos?sort=updated"
    
    response = requests.get(url)
    
    if response.status_code == 200:
        repos = response.json()
        
        # Clear old repos to avoid duplicates during update
        Repository.objects.filter(owner=user_profile).delete()
        
        for repo in repos:
            # Only saving public, non-forked repos (optional logic)
            if not repo['fork']:
                Repository.objects.create(
                    owner=user_profile,
                    name=repo['name'],
                    description=repo['description'],
                    url=repo['html_url'],
                    language=repo['language'],
                    stars=repo['stargazers_count']
                )
        return True
    return False