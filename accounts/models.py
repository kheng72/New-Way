from django.db import models
from django.contrib.auth.models import AbstractUser

class Role(models.Model):
    roleId = models.AutoField(primary_key=True)
    name = models.CharField(max_length=50, unique=True)
    
    def __str__(self):
        return self.name

class Major(models.Model):
    majorId = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100, unique=True)
    
    def __str__(self):
        return self.name

class User(AbstractUser):
    # Existing fields from AbstractUser include username, first_name, last_name, email, etc.
    student_id = models.CharField(max_length=20, blank=True, null=True, unique=True)
    prefix = models.CharField(max_length=20, blank=True, null=True)
    nickname = models.CharField(max_length=50, blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    profile_image = models.ImageField(upload_to='profiles/', blank=True, null=True)
    role = models.ForeignKey(Role, on_delete=models.SET_NULL, null=True, blank=True, related_name='users')
    major = models.ForeignKey(Major, on_delete=models.SET_NULL, null=True, blank=True, related_name='users')
    generation = models.CharField(max_length=20, blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    
    def __str__(self):
        return f"{self.first_name} {self.last_name} ({self.username})"
