from django.db import models

# Create your models here.
class Project(models.Model):
    title = models.CharField(max_length=100)
    description= models.TextField()
    github_link = models.URLField(blank=True)
    tech_stack = models.CharField(max_length=200)
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.title
class Skill(models.Model):
    name = models.CharField(max_length=50)
    category = models.CharField(max_length=50)
    def __str__(self):
        return self.name   
class Education(models.Model):
    degree = models.CharField(max_length=100)
    institution = models.CharField(max_length=150)
    start_year = models.IntegerField()
    end_year = models.IntegerField()
    description = models.TextField(blank=True)
    def __str__(self):
        return self.degree    
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return self.name     