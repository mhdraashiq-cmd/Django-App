from django.urls import path, include
from . import views

urlpatterns = [
    path("",views.indexpage,name="index"),
    path('signup/', views.signuppage, name='signup'),
    path("registeruser/",views.registeruser,name="register"),
    path("otppage/",views.OTPpage,name="otppage"),
    path("otp/",views.OTPverify,name="otp"),
    path("loginpage/",views.loginpage,name="loginpage"),
    path("loginuser/",views.loginuser,name="loginuser"),
    path("profile/<int:pk>",views.profile,name="profile"),
    path("updateprofile/<int:pk>",views.updateprofile,name="updateprofile"),
    #path("joblist/",views.candidatejoblistpage,name="joblist"),

    ################################# company ##########################################
    path("companyindex/",views.companyindexpage,name="companyindex"),
    path("companyprofilepage/<int:pk>",views.companyprofilepage,name="companyprofilepage"),
    path("updatecompanyprofile/<int:pk>",views.updatecompanyprofile,name="updatecompanyprofile"),
    path("jobpostpage/",views.jobpostpage,name="jobpostpage"),
    path("jobpost/",views.jobdetailsubmit,name="jobpost"),
    path("joblistpage/",views.joblistpage,name="joblistpage"),
    path("companylogout/",views.companylogout,name="companylogout"),
    path("joblist/",views.joblist,name="joblist"),
    path("jobdetails/<int:pk>/",views.jobdetails,name="jobdetails"),

]