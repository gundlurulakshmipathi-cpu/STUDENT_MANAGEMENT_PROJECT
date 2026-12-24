from django.db import models

class Student(models.Model):
    roll_no=models.IntegerField(unique=True)
    name=models.CharField(max_length=100)
    email=models.EmailField()
    course=models.CharField(max_length=100)
    marks=models.IntegerField()
def __str__(self):
    return self.name
