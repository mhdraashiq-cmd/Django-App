from django.db import models
from django.utils import timezone
timezone.now

# Create your models here.
class UserMaster(models.Model):
    email = models.EmailField(max_length=50)
    password = models.CharField(max_length=50)
    otp = models.IntegerField()
    role = models.CharField(max_length=50)
    is_active = models.BooleanField(default=True)
    is_verified = models.BooleanField(default=False)
    is_created = models.DateTimeField(default=timezone.now)
    is_updated = models.DateTimeField(auto_now_add=True)


class Candidate(models.Model):
    user_id = models.ForeignKey(UserMaster,on_delete=models.CASCADE)
    username = models.CharField(max_length=50)
    email = models.EmailField(max_length=50)
    contact = models.CharField(max_length=50)
    dob = models.CharField(max_length=50)
    gender = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    country = models.CharField(max_length=50)
    address = models.CharField(max_length=150)
    highestedu = models.CharField(max_length=150)
    skills = models.CharField(max_length=150)
    experience = models.CharField(max_length=150)
    lnkd = models.CharField(max_length=150)
    career = models.CharField(max_length=300)
    profile_pic = models.ImageField(upload_to="app/img/candidate")
    resume = models.FileField(upload_to='app/resume/candidate', blank=True, null=True)

class company(models.Model):
    user_id = models.ForeignKey(UserMaster,on_delete=models.CASCADE)
    username = models.CharField(max_length=50) 
    company_name = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    city = models.CharField(max_length=50)
    contact = models.CharField(max_length=50)
    address = models.CharField(max_length=50)
    logo_pic = models.ImageField(upload_to="app/img/company")




