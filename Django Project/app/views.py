from django.shortcuts import render,redirect
from . models import *
from random import randint

# Create your views here.

def indexpage(request):
    return render(request,"app/index.html")

def signuppage(request):
    return render(request, 'app/signup.html')

def registeruser(request):
    if request.POST['role']=="candidate":
        role = request.POST['role']
        uname = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        cpassword = request.POST['cpassword']

        user = UserMaster.objects.filter(email=email)

        if user:
            message = "User already exist"
            return render(request,"app/signup.html",{'msg':message})
        
        else:
            if password == cpassword:
                otp = randint(100000,999999)
                newuser = UserMaster.objects.create(role=role,otp=otp,email=email,password=password)
                newcand = Candidate.objects.create(user_id=newuser,username=uname)

                return render(request,"app/otpverify.html",{'email':email})
            
    else:
        print("Company Registration")

def OTPpage(request):
    return render(request,"app/otpverify.html")

def OTPverify(request):
    email = request.POST['email']
    otp = int(request.POST['otp'])

    user=UserMaster.objects.get(email=email)

    if user:
        if user.otp == otp:
            message = "OTP Verfied"
            return render(request,"app/login.html",{'msg':message})
        else:
            message = "Incorrect OTP"
            return render(request,"app/otpverify.html",{'msg':message})
    else:
        return render(request,"app/signup.html")
    
def loginpage(request):
    return render(request,"app/login.html")

def loginuser(request):
    if request.POST['role'] == "candidate":
        email = request.POST['email']
        password = request.POST['password']

        user = UserMaster.objects.get(email=email)

        if user:
            if user.password == password and user.role == "candidate":
                can = Candidate.objects.get(user_id=user)
                request.session['id'] = user.id
                request.session['role'] = user.role
                request.session['username'] = can.username
                request.session['email'] = user.email

                return redirect('index')
            else:
                message = "Password didnt match"
                return render(request, "app/login.html",{'msg':message})
        else:
            message = "User does not exist"
            return render(request, "app/login.html",{'msg':message})
        
def profile(request,pk):
        user = UserMaster.objects.get(pk=pk)
        can = Candidate.objects.get(user_id=user)
        return render(request, "app/profile.html",{'user':user,'can':can})

def updateprofile(request,pk):
    user = UserMaster.objects.get(pk=pk)

    if user.role == "candidate":
        can = Candidate.objects.get(user_id=user)
        can.contact = request.POST['contact']
        can.dob = request.POST['dob']
        can.gender = request.POST['gender']
        can.city = request.POST['city']
        can.state = request.POST['state']
        can.country = request.POST['country']
        can.address = request.POST['address']
        can.highestedu = request.POST['highestedu']
        can.skills = request.POST['skills']
        can.experience = request.POST['experience']
        can.lnkd = request.POST['lnkd']
        can.career = request.POST['career']
        can.profile_pic = request.FILES['profile_pic']
        can.resume = request.POST.get('resume')
        can.save()

        url = f'/profile/{pk}'   #formatting URL

        return redirect(url)

        


