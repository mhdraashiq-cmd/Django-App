from django.db import models

# Create your models here.

# Model created
class Teacher(models.Model):
    firstname = models.CharField(max_length=50)
    lastname = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    contact = models.CharField(max_length=50)

    # Converts the object into string
    def __str__(self) -> str:  #string representation of an object
        return self.firstname
