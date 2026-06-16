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

def loginpage(request):
    return render(request,"app/login.html")

def loginuser(request):
    if request.method == "POST":
        email = request.POST['email']
        password = request.POST['password']

        #check mail id with database

        User = user.objects.get(Email=email)

        if User:
            if User.Password == password:
                request.session['Firstname'] = User.Firstname
                request.session['Lastname'] = User.Lastname
                request.session['Email'] = User.Email
                
                return render(request,'app/home.html')
            
            else:
                message = "Password doesnt match"
                return render(request,"app/login.html",{'msg':message})
        else:
            message = "User doesnt exist"
            return render(request,"app/register.html",{'msg':message})

