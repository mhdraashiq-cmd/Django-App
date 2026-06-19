from django.shortcuts import render
from .models import *
from django.http import HttpResponse

# Create your views here.

def index(request):
    posts = Post.objects.all()
    return render(request,'app/index.html',{'posts':posts})

def likepost(request):
    if request.method == "GET":
        post_id = request.GET['post_id']   #post id
        likedpost = Post.objects.get(pk=post_id)  #getting post which are liked
        l = Like(post=likedpost)
        l.save() #saves into the database
        return HttpResponse("Success !")
    else:
        return HttpResponse("Request Failed")


