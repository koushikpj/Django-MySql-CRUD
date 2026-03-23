from django.urls import path,include 
from . import views
urlpatterns = [
path("",views.InsertPageViews,name="insertpage"), 
path("insert/",views.InsertData,name="insertt"),
#here we connot give " " blang inside the two page so in seacond time we have given    
#insert/
#"""
#here name = "insert" is used to show that through this pathicular name we are calling this paticular view
path("showpage/",views.ShowPage,name="showpagee"),
path("createpage/",views.CreatePage,name="createpagee"),
path("editpage/<int:pk>/", views.EditPage, name="editpage"),
path("deletepage/<int:pk>/", views.Deletedata, name="deletepage")



]