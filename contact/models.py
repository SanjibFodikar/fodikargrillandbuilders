from django.db import models
from tinymce.models import HTMLField

class Contact(models.Model):
    contact_icon=models.CharField(max_length=50)
    contact_title=models.CharField(max_length=50)
    contact_description=models.TextField()
 

class Team(models.Model):
    team_image = models.URLField(max_length=500, blank=True, null=True)
    team_name=models.CharField(max_length=50)
    team_title=models.CharField(max_length=50)
    team_des=HTMLField()
    def __str__(self):
        return self.team_name


class ContactForm(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(unique=True)
    subject=models.CharField(max_length=50)
    message=models.TextField()
# Create your models here.

