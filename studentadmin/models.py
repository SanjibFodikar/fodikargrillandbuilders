from django.db import models


class Student(models.Model):
    name=models.CharField(max_length=100)
    roll=models.IntegerField()
    email=models.EmailField()
# Create your models here.




class formExercise(models.Model):
    name=models.CharField(max_length=50,blank=False)
    email=models.EmailField(unique=True)