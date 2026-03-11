from django.db import models

# Create your models here.
class student(models.Model):
    Name=models.CharField(max_length=100)
    Email=models.EmailField()
    City=models.CharField(max_length=100)
    Password=models.CharField(max_length=100)