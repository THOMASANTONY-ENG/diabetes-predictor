from django.db import models

# Create your models here.

class Patient(models.Model):

    pregnancies = models.IntegerField()
    glucose = models.IntegerField()
    blood_pressure = models.IntegerField()
    bmi = models.FloatField()
    age = models.IntegerField()

    result = models.CharField(max_length=50)

    def __str__(self):
        return str(self.glucose)