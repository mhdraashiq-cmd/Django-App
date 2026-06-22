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
            

    elif request.POST['role']=="company":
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
                    newcand = Company.objects.create(user_id=newuser,username=uname)

                    return render(request,"app/otpverify.html",{'email':email})
            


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
        
    else:
        if request.POST['role'] == "company":
            email = request.POST['email']
            password = request.POST['password']

            user = UserMaster.objects.get(email=email)

            if user:
                if user.password == password and user.role == "company":
                    can = Company.objects.get(user_id=user)
                    request.session['id'] = user.id
                    request.session['role'] = user.role
                    request.session['username'] = can.username
                    request.session['email'] = user.email
    
                    return redirect('companyindex')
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
        can.profile_pic = request.FILES.get('profile_pic')
        can.resume = request.FILES.get('resume')
        can.save()

        url = f'/profile/{pk}'   #formatting URL

        return redirect(url)

############################## COMPANY ############################################
        
def companyindexpage(request):
    return render(request,"app/company/index.html")

def companyprofilepage(request,pk):
    user = UserMaster.objects.get(pk=pk)
    com = Company.objects.get(user_id=user)
    return render(request,"app/company/com_profile.html",{'user':user,'com':com})

def updatecompanyprofile(request,pk):
    user = UserMaster.objects.get(pk=pk)
    if user.role == "company":
        com = Company.objects.get(user_id=user)
        com.username = request.POST['username']
        com.company_name = request.POST['company_name']
        com.contact = request.POST['contact']
        com.website = request.POST['website']
        com.city = request.POST['city']
        com.state = request.POST['state']
        com.address = request.POST['address']
        com.description = request.POST['description']
        com.logo_pic = request.FILES.get('logo_pic')
        com.save()

        url = f'/companyprofilepage/{pk}'

        return redirect(url)
    
def jobpostpage(request):
    return render(request,"app/company/jobpost.html")

def jobdetailsubmit(request):
    userid = request.session.get('id')
    print(userid)

    if not userid:
        return redirect('loginpage')

    user = UserMaster.objects.filter(id=userid).first()

    if not user:
        return redirect('login')

    if user.role == "company":
        com = Company.objects.get(user_id=user)
        jobname = request.POST['jobname']
        companyemail = request.POST['companyemail']
        companycontact = request.POST['companycontact']
        companyname = request.POST['companyname']
        companyaddress = request.POST['companyaddress']
        jobdescription = request.POST['jobdescription']
        qualification = request.POST['qualification']
        responsibilties = request.POST['responsibilties']
        location = request.POST['location']
        companywebsite = request.POST['companywebsite']
        salarypackage = request.POST['salarypackage']
        experience = request.POST['experience']
        company_logo = request.FILES['company_logo']

        newjob = JobDetails.objects.create(company_id = com,
                                           jobname = jobname,
                                           companyemail = companyemail,
                                           companycontact = companycontact,
                                           companyname = companyname,
                                           companyaddress = companyaddress,
                                           jobdescription = jobdescription,
                                           qualification = qualification,
                                           responsibilties = responsibilties,
                                           location = location,
                                           companywebsite = companywebsite,
                                           salarypackage = salarypackage,
                                           experience = experience,
                                           company_logo = company_logo)
        
        message = "Job Post Success"
        return render(request,"app/company/jobpost.html",{'msg':message})
    
    return redirect('loginpage')

def joblistpage(request):
    all_job = JobDetails.objects.all()
    return render(request,"app/company/jobpostlist.html",{'all_job':all_job})

def candidatejoblistpage(request):
    all_job = JobDetails.objects.all()
    return render(request,"app/job-list.html",{'all_job':all_job})

def companylogout(request):
    request.session.flush()
    return redirect('index')

def joblist(request):
    jobs = JobDetails.objects.all()
    return render(request, "app/company/joblist.html", {"jobs": jobs})


def jobdetails(request, pk):
    job = JobDetails.objects.get(id=pk)
    return render(request, "app/company/jobdetails.html", {"job": job})





