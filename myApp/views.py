from django.shortcuts import render , redirect
from .models import * 
def InsertPageViews(request):
    return render(request,"app/insert.html")
def InsertData(request):
    fname = request.POST['fname']
    lname = request.POST['lname']
    email = request.POST['email']
    contact = request.POST['contact'] 
    #creating the object of Model cllass 
    #Create methode is used to insert which is discussed in previous session.
    newUser = Student.objects.create(First_name=fname,Last_name=lname,Email=email,Contact=contact) 
    #hwew newUser means we are creating the object of model class 
    #After Inserting Render it on show.html
    # return render(request,"app/edit.html") 
    return redirect('showpagee') 
#here you are rendering the template i.e you are creating a view  so go to urls.py and create the new url
def CreatePage(request):
    return redirect('showpagee')
def ShowPage(request):
    # select * from the table 
    # we fire Django query that is orm query  we fire all() methode of orm
    all_data = Student.objects.all()
    #here the data that is fetched is sent to the database in the form of key and value pair i.e in the form of dictionary
    return render(request,"app/show.html",{'key1':all_data})
def EditPage(request, pk): 
    get_data = Student.objects.get(id=pk)  # Changed here
    
    if request.method == "POST":
        # Handle form submission from edit2.html
        get_data.First_name = request.POST.get('fname')
        get_data.Last_name = request.POST.get('lname')
        get_data.Email = request.POST.get('email')
        get_data.Contact = request.POST.get('contact')
        get_data.save()
        return redirect('showpagee')
    
    # Handle GET request
    return render(request, "app/edit2.html", {'key2': get_data}) 
#delete the data view 
def Deletedata(request,pk):
    data = Student.objects.get(id=pk) 
    data.delete()
    return redirect('showpagee')  
    
    