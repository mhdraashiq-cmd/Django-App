from django.shortcuts import render, redirect
from .models import * #gets all the class functions from models.py

# Create your views here.

def insertpage(request):
    return render(request,"app/insert.html")

def insertdata(request):

    if request.method == "POST":
    # data comes from html to view
        fname = request.POST.get('fname')
        lname = request.POST.get('lname')
        email = request.POST.get('email')
        contact = request.POST.get('contact')

    #inserting data into table
        newuser = Student.objects.create(Firstname=fname,       
                                     Lastname=lname,
                                     Email=email,
                                     Contact=contact)      

    # after insert render on show.html #newuser is the object

    return redirect('show') #single inverted camas

def showpage(request):
    all_data = Student.objects.all()
    return render(request,"app/show.html",{'key1':all_data})
    


