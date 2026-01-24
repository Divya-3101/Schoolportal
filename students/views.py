from django.shortcuts import render,redirect
from .models import Student
from .forms import StudentsForm
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required

# Create your views here.

def add_student(request):
    if request.method == 'POST':
        form = StudentsForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentsForm()
    
    return render(request,'students/add_student.html',{'form':form})



@login_required
def student_list(request):
    students = Student.objects.all()
    return render(request,'students/student_list.html',{'students':students})


def user_login(request):
    if request.method=='POST':
        username=request.POST['username']
        password=request.POST['password']
        user=authenticate(request,username=username,password=password)
        if user is not None:
            login(request,user)
            return redirect('student_list')
    else:
        return render(request,'students/login.html',{'error':'Invalid credentials'})
    return render(request,'students/login.html')

def user_logout(request):
    logout(request)
    return redirect('login')