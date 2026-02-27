from django.shortcuts import render,redirect
from .forms import StudentForm
from .models import Student
from django.contrib import  messages
from django.contrib.auth.forms import UserCreationForm

# Create your views here.
def index(request):
    return render(request, 'user/index.html')
#crud
#c-create-add a record into the database
def create_student(request):
    form=StudentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('index')
    return render(request, 'admin/studentform.html',{'form':form})
def read_students(request):
    students = Student.objects.all()
    return render(request, 'admin/admindashboard.html',{'students': students})
#update-update a record in the database
def update_student(request, id):
    student =get_object_or_404(Student,pk=id)
    form=StudentForm(request.POST or None,instance=student)

    return render(request,'admin/studentform.html',{'form':form})
#d-delete-remove a record from the database
def  update_student(request, id):
    student = Student.objects.get(id=id)
    form = StudentForm(instance=student)
    if form.is_valid():
        form.save()
        messages.success(request, 'Student added successfully!')
        return redirect('students')
    return render(request, 'admin/studentform.html', {'form':form})
def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('students')
#create user
def register_user(request):
    form = UserCreationForm(request.POST or None)
    
    return render(request, 'user/register.html')
     
