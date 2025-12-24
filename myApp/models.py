from django.db import models

class StudentModel(models.Model):
    Name=models.CharField(max_length=100)
    Age=models.IntegerField()
    Contact=models.CharField(max_length=20)
    City=models.CharField(max_length=50)
    Department=models.CharField(max_length=100)
    Email=models.EmailField(unique=True)

class TeacherModel(models.Model):
    Name=models.CharField(max_length=100)
    Subject=models.CharField(max_length=100)
    District=models.CharField(max_length=50)
    JoiningDate=models.DateField()
    Email=models.EmailField(unique=True)
    
