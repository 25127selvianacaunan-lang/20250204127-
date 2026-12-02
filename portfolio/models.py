
from django.db import models

class Profile(models.Model):
    full_name = models.CharField(max_length=100)
    profession = models.CharField(max_length=100)
    biography = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=150)
    photo = models.ImageField(upload_to='profile/', blank=True)

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField(max_length=150)
    level = models.CharField(max_length=100)
    start_year = models.IntegerField()
    end_year = models.IntegerField()

    def __str__(self):
        return self.institution


class Skill(models.Model):
    name = models.CharField(max_length=100)
    percentage = models.IntegerField(default=50)

    def __str__(self):
        return self.name


class Project(models.Model):
    name = models.CharField(max_length=150)
    description = models.TextField()
    technology = models.CharField(max_length=200)
    image = models.ImageField(upload_to='projects/', blank=True)
    link = models.URLField(blank=True)

    def __str__(self):
        return self.name


class Experience(models.Model):
    company = models.CharField(max_length=150)
    position = models.CharField(max_length=100)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField(null=True, blank=True)

    def __str__(self):
        return self.company


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=150)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name}: {self.subject}"
