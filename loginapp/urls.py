from django.urls import path
from .import views

urlpatterns = [
    path('getadduserpage/', views.GetAddUserPage, name='getadduserpage'),
    path('createuser/', views.createUser, name='createuser'),
    path('', views.GetShowallUser, name='getshowalluser'),

    path('searchuser/', views.Searchuser, name='searchuser'),
    path('getupdateuser/', views.GetUpdateUserPage, name='getupdateuser'),
    path('showuserforupdatepage/', views.Getupdateuser, name='showuserforupdatepage'),
    path('updateuser/', views.UpdateUser, name='updateuser'),
    path('deleteuser/<str:username>', views.DeleteUser, name='deleteuser'),

    path('getloginpage/', views.GetLoginPage, name='getloginpage'),
    path('loginuser/', views.LoginUser, name='loginuser'),
    path('logoutuser/', views.Logout, name='logoutuser')
]