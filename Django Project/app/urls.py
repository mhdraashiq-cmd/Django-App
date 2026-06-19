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
    path("updateprofile/<int:pk>",views.updateprofile,name="updateprofile")

]