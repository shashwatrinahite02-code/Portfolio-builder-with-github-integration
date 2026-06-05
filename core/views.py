from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import UserProfile, Repository
from .github_utils import fetch_github_repos
from django.contrib.auth.models import User

# 1. Dashboard: User enters github username & updates data
@login_required
def dashboard(request):
    profile, created = UserProfile.objects.get_or_create(user=request.user)
    
    if request.method == "POST":
        github_user = request.POST.get('github_username')
        profession = request.POST.get('profession')
        
        profile.github_username = github_user
        profile.profession = profession
        profile.save()
        
        # Trigger the fetch function
        fetch_github_repos(profile)
        
    return render(request, 'dashboard.html', {'profile': profile})

# 2. Public Portfolio: The generated site
def public_portfolio(request, username):
    user = get_object_or_404(User, username=username)
    profile = UserProfile.objects.get(user=user)
    repos = Repository.objects.filter(owner=profile)
    
    # Logic for Skill Chart (Count languages)
    languages = {}
    for repo in repos:
        if repo.language:
            languages[repo.language] = languages.get(repo.language, 0) + 1
            
    return render(request, 'portfolio_theme_1.html', {
        'profile': profile,
        'repos': repos,
        'languages': languages
    })

def home(request):
    return render(request, 'home.html')