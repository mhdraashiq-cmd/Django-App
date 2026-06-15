from django.urls import path,include
from .import views
urlpatterns = [
    path("",views.insertpage,name="insertpage"),
    path("insert/",views.insertdata,name="insert"),
    path("show/",views.showpage,name="show"),
    path("edit/<int:pk>",views.editpage,name="edit"),
    path("update/<int:pk>",views.updatedata,name="update"),
    path("delete/<int:pk>",views.deletedata,name="delete"),
]