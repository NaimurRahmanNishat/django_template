from django.db import models

# Create your models here.

class studentModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    department = models.CharField(max_length=50)
    address = models.TextField(max_length=200)

    def __str__(self):
        return self.name + " - " + self.email + " - " + self.department + " - " + self.address


class teacherModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=100)
    faculty = models.CharField(max_length=50)
    address = models.TextField(max_length=200)

    def __str__(self):
        return self.name + " - " + self.email + " - " + self.faculty + " - " + self.address
    

class StuffModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    department = models.CharField(max_length=50)
    address = models.CharField(max_length=200)

    def __str__(self):
        return self.name + " - " + self.email + " - " + self.department + " - " + self.address 
    

class ManagementModel(models.Model):
    name = models.CharField(max_length=100)
    email = models.CharField(max_length=100)
    position = models.CharField(max_length=50)
    department = models.CharField(max_length=200)

    def __str__(self):
        return f"{self.name} - {self.email} - {self.position} - {self.department}"