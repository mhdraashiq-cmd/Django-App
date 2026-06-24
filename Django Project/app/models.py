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
    contact = models.CharField(max_length=50, null=True, blank=True)
    dob = models.DateField(null=True, blank=True)
    gender = models.CharField(max_length=50, null=True, blank=True)
    city = models.CharField(max_length=50, null=True, blank=True)
    state = models.CharField(max_length=50, null=True, blank=True)
    country = models.CharField(max_length=50, null=True, blank=True)
    address = models.CharField(max_length=150, null=True, blank=True)
    highestedu = models.CharField(max_length=150, null=True, blank=True)
    skills = models.CharField(max_length=150, null=True, blank=True)
    experience = models.CharField(max_length=150, null=True, blank=True)
    lnkd = models.CharField(max_length=150, null=True, blank=True)
    career = models.CharField(max_length=300, null=True, blank=True)
    profile_pic = models.ImageField(upload_to="app/img/candidate", null=True, blank=True)
    resume = models.FileField(upload_to='app/resume/candidate', null=True, blank=True)

class Company(models.Model):
    user_id = models.ForeignKey(UserMaster,on_delete=models.CASCADE)
    username = models.CharField(max_length=50) 
    company_name = models.CharField(max_length=150, null=True, blank=True)
    state = models.CharField(max_length=50, null=True, blank=True)
    city = models.CharField(max_length=50, null=True, blank=True)
    contact = models.CharField(max_length=50, null=True, blank=True)
    address = models.CharField(max_length=250, null=True, blank=True)
    website = models.CharField(max_length=250, null=True, blank=True)
    description = models.CharField(max_length=550, null=True, blank=True)
    logo_pic = models.ImageField(upload_to="app/img/company", null=True, blank=True)

class JobDetails(models.Model):
    company_id = models.ForeignKey(Company,on_delete=models.CASCADE)
    jobname = models.CharField(max_length=250, null=True, blank=True)
    companyname = models.CharField(max_length=250, null=True, blank=True)
    companyaddress = models.CharField(max_length=250, null=True, blank=True)
    jobdescription = models.TextField(max_length=500, null=True, blank=True)
    qualification = models.CharField(max_length=250, null=True, blank=True)
    responsibilties = models.CharField(max_length=250, null=True, blank=True)
    location = models.CharField(max_length=250, null=True, blank=True)
    companywebsite = models.CharField(max_length=250, null=True, blank=True)
    companyemail = models.EmailField(max_length=250, null=True, blank=True)
    companycontact = models.CharField(max_length=25, null=True, blank=True)
    salarypackage = models.CharField(max_length=250, null=True, blank=True)
    experience = models.CharField(max_length=250, null=True, blank=True)
    company_logo = models.ImageField(upload_to="app/img/jobpost", null=True, blank=True)

class ApplyList(models.Model):
    candidate = models.ForeignKey(Candidate,on_delete=models.CASCADE)
    job = models.ForeignKey(JobDetails,on_delete=models.CASCADE)
    experience = models.CharField(max_length=250, null=True, blank=True)
    education = models.CharField(max_length=200)
    website = models.CharField(max_length=200)
    gender = models.CharField(max_length=200)
    resume = models.FileField(upload_to="app/resume/company")






