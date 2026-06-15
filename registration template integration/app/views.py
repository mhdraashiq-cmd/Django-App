from django.shortcuts import render
from .models import *

# Create your views here.

#view for register page

def registerpage(request):
    return render(request,"app/register.html")

def user_register(request):
    if request.method == "POST":
        fname = request.POST['fname']
        lname = request.POST['lname']
        email = request.POST['email']
        contact = request.POST['contact']
        password = request.POST['password']
        cpassword = request.POST['cpassword']

        # check whether the user alr exist or not
        User = user.objects.filter(Email=email)
        if User:
            message = "user email alr exist"
            return render(request,"app/register.html",{'msg':message})
        else:
            if password == cpassword:
                newuser=user.objects.create(Firstname=fname,
                                           Lastname=lname,
                                           Email=email,
                                           Contact=contact,
                                           Password=password)
                message = "Successfully registered"
                return render(request,"app/login.html",{'msg':message})
            
            else:
                message="Password mismatch"
                return render(request,"app/register.html",{'msg':message})

