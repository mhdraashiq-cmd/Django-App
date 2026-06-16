from django.db import models

# Create your models here.
class imagedata(models.Model):
    Imagename = models.CharField(max_length=50)
    Image = models.ImageField(upload_to="img/")