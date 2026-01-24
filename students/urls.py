from django.urls import path
from .views import student_list,add_student,user_login,user_logout

urlpatterns = [
    path('',student_list,name='student_list'),
    path('add/',add_student,name='add_student'),
    path('login/',user_login,name='login'),
    path('logout/',user_logout,name='logout')
]
