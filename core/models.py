from django.db import models
from django.contrib.auth.models import User

class UserProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE)
    github_username = models.CharField(max_length=100)
    bio = models.TextField(blank=True)
    profession = models.CharField(max_length=100, default="Developer")
    # You can add themes later: theme_color = models.CharField(...)

    def __str__(self):
        return self.user.username

class Repository(models.Model):
    owner = models.ForeignKey(UserProfile, on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    url = models.URLField()
    language = models.CharField(max_length=50, blank=True, null=True)
    stars = models.IntegerField(default=0)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.name