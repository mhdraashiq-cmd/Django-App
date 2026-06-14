from django.urls import path,include
from .import views
urlpatterns = [
    path("",views.insertpage,name="insertpage"),
    path("insert/",views.insertdata,name="insert"),
    path("show/",views.showpage,name="show")
]