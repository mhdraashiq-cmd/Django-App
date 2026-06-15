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

def editpage(request,pk): #pk is primary key
    # fetching data of particular id 
    get_data = Student.objects.get(id=pk)
    return render(request,"app/edit.html",{'key2':get_data})

#update data
def updatedata(request,pk):
    up_data = Student.objects.get(id=pk)
    up_data.Firstname = request.POST['fname']
    up_data.Lastname = request.POST['lname']
    up_data.Email = request.POST['email']
    up_data.Contact = request.POST['contact']

    up_data.save()

    return redirect('show')

def deletedata(request,pk):
    del_data = Student.objects.get(id=pk)
    del_data.delete()

    return redirect('show')
    


