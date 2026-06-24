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
    path("joblist/",views.joblist,name="joblist"),
    path("apply/<int:pk>",views.applypage,name="apply"),
    path("applyjob/<int:pk>",views.applyjob,name="applyjob"),

    ################################# company ##########################################
    path("companyindex/",views.companyindexpage,name="companyindex"),
    path("companyprofilepage/<int:pk>",views.companyprofilepage,name="companyprofilepage"),
    path("updatecompanyprofile/<int:pk>",views.updatecompanyprofile,name="updatecompanyprofile"),
    path("jobpostpage/",views.jobpostpage,name="jobpostpage"),
    path("jobpost/",views.jobdetailsubmit,name="jobpost"),
    path("joblistpage/",views.joblistpage,name="joblistpage"),
    path("companylogout/",views.companylogout,name="companylogout"),
    path("jobdetails/<int:pk>/",views.jobdetails,name="jobdetails"),
    path("appyjoblist/",views.jobapplylist,name="applylist"),

    ######################################## ADMIN ###############################################

    path("adminloginpage/",views.adminloginpage,name="adminloginpage"),
    path("adminindex/",views.adminindexpage,name="adminindex"),
    path("adminlogin/",views.adminlogin,name="adminlogin"),
    path("adminuserlist/",views.adminuserlist,name="adminuserlist"),
    path("admincompanylist/",views.admincompanylist,name="admincompanylist"),
    path("userdelete/<int:pk>",views.userdelete,name="userdelete"),
    path("verifycompanypage/<int:pk>",views.verifycompanypage,name="verifycompanypage"),
    path("verifycompany/<int:pk>",views.verifycompany,name="verifycompany"),
    path("companydelete/<int:pk>",views.companydelete,name="companydelete"),
]