from django.db import models

class Student(models.Model):
    First_name = models.CharField(max_length=50)
    Last_name = models.CharField(max_length=50)
    Email = models.EmailField(max_length=60)
    Contact = models.BigIntegerField()
# Create your models here.
