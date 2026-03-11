from django.db import models

# Create your models here.

class Employee(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Contact=models.CharField(max_length=11)
    Image=models.ImageField(upload_to='image')
    Code=models.CharField(max_length=20)
    Dept= models.CharField(max_length=20,null=True)
    

class Department(models.Model):
    Dep_name = models.CharField(max_length=20)
    Dep_desc = models.CharField(max_length=20)
    Dep_head = models.CharField(max_length=20)
    
class Query(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Dept=models.CharField(max_length=50)
    Query=models.TextField()
    Status=models.CharField(default='pending')
    Reply=models.CharField(max_length=200,null=True)

class item(models.Model):
    item_name=models.CharField(max_length=50)
    item_desc=models.CharField(max_length=100)
    item_price=models.CharField(max_length=100)
    item_image=models.ImageField(upload_to='image')
    item_color=models.CharField(max_length=100)
    item_category=models.CharField(max_length=100)
    item_quantity=models.IntegerField(null=True)
