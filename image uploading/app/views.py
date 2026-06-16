from django.shortcuts import render, redirect
from .models import *

# Create your views here.

def index(request):
    return render(request,"app/index.html")

def uploadimage(request):
    if request.method == "POST":
        imagename = request.POST['imgname'] #this imgname should be same as menioned in index.html
        pics = request.FILES['image']

        newimage = imagedata.objects.create(Imagename=imagename,Image=pics)

        return redirect('show')
    
def imagefetch(request):  
    all_image = imagedata.objects.all()  #only the image file location is saved in the database not the image
    return render(request,'app/show.html',{'key1': all_image})