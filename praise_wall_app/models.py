from django.db import models

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)
    active = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)


class Person(models.Model):
    name = models.CharField(max_length=100)
    position = models.CharField(max_length=100)
    avatar_url = models.URLField(max_length=500, blank=True, null=True)
    team = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='members')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    
class Praise(models.Model):
    author_name = models.CharField(max_length=100)
    person = models.ForeignKey(Person, on_delete=models.CASCADE, related_name='praises')
    text = models.TextField(max_length=1000)
    created_at = models.DateTimeField(auto_now_add=True)
