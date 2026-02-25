from django.db import models

# Create your models here.

class Patient(models.Model):
    firstname = models.CharField(max_length = 200)
    lastname = models.CharField(max_length=50)
    dob = models.DateField()
    age = models.IntegerField()
    gender = models.CharField(max_length=20)
    dateregisterd = models.DateTimeField()
    medicalhistory = models.TextField()

    def __str__(self):
        return self.firstname +" "+ self.lastname 
    

class Doctor(models.Model):
    firstname = models.CharField(max_length = 200)
    lastname = models.CharField(max_length=50)
    email= models.EmailField()
    phone_number = models.CharField()
    specialization = models.CharField(max_length=20)
    yearofexperience = models.IntegerField()
    

    def __str__(self):
        return self.firstname +" "+ self.lastname 
 
class MyAppointments(models.Model):
    name = models.CharField(max_length = 200)
    email= models.EmailField()
    phone = models.CharField()
    datetime = models.DateTimeField()
    department = models.CharField(max_length=10)
    doctor = models.CharField(max_length=100)
    message = models.TextField()
    

    def __str__(self):
        return self.name
           
        
    