from django.db import models

# Create your models here.

class StudentDetails(models.Model):
    name = models.CharField(max_length=100)
    age = models.IntegerField()
    email = models.EmailField(unique=True)
    registration_date = models.DateTimeField()
    registration_number = models.TextField(unique=True)
    class_name = models.TextField()
    course = models.TextField()

    def __str__(self):
        return self.name + " (" + str(self.age) + " years old, " + self.email + ")"