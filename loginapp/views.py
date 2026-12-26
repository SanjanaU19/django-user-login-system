from django.shortcuts import render,redirect
from .models import User_Info
from django.db import connection 
from django.contrib.auth import logout
# Create your views here.

def GetAddUserPage(request):
    return render(request,'usertemplates/createuser.html')

def createUser(request):
    if request.method == "POST":
        username = request.POST['uname']
        password = request.POST['passwd']
        mobileno = request.POST['mobno']

        User_Info.objects.create(
            username = username,
            password = password,
            mobileno = mobileno,
        )
        return redirect('getshowalluser')

def GetShowallUser(request):
    userdb = User_Info.objects.all()
    return render(request,'usertemplates/showalluser.html',{'userdb':userdb})

def Searchuser(request):
    username = request.GET['username']
    userdb = User_Info.objects.filter(username = username)
    return render(request,'usertemplates/showalluser.html',{'userdb':userdb})

def GetUpdateUserPage(request):
    return render(request,'usertemplates/updateuser.html')

def Getupdateuser(request):
    username = request.POST['uname']
    userdb = User_Info.objects.get(username = username)
    return render(request,'usertemplates/updateuser.html',{'userdb':userdb})

def UpdateUser(request):
    username = request.POST['uname']
    User_Info.objects.filter(username = username).update(
        password = request.POST['passwd'],
        mobileno =  request.POST['mobno']
    )
    return redirect('getshowalluser')

def DeleteUser(request,username):
    User_Info.objects.filter(username = username).delete()
    userdb = User_Info.objects.all()
    return render(request,'usertemplates/showalluser.html',{'userdb':userdb})

def GetLoginPage(request):
    return render(request,'usertemplates/login.html')

def LoginUser(request):
    if request.method == "POST":
        username = request.POST['uname']
        password = request.POST['passwd']

        userdb = User_Info.objects.filter(
            username = username,
            password = password
        )

        if userdb:
            userdb = User_Info.objects.all()
            return render(request,'usertemplates/showalluser.html',{'userdb':userdb})
        else:
            return render(request,'usertemplates/login.html',{'msg':"Username and Password are Incorrect!!"})
    # return render(request, 'usertemplates/login.html')

def Logout(request):
    logout(request)
    return render(request,'usertemplates/login.html')