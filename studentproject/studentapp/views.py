from django.shortcuts import render,redirect
from .models import Student
# Create your views here.

def home(request):
    return render(request,"home.html")
def add_student(request):
    if request.method=="POST":
        roll_no=request.POST['roll_no']
        name=request.POST['name']
        email=request.POST['email']
        course=request.POST['course']
        marks=request.POST['marks']
        Student.objects.create(
            roll_no=roll_no,
            name=name,
            email=email,
            course=course,
            marks=marks
        )
        
        return redirect('home')
    return render(request, 'add_student.html')
def view_students(request):
    students=Student.objects.all()
    return render(request,'view_students.html',{'students':students})
def update_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.roll_no = request.POST['roll_no']
        student.name = request.POST['name']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.marks = request.POST['marks']

        student.save()

        return redirect('view_students')

    return render(request, 'update_student.html', {'student': student})
    
def delete_student(request,id):
    student=Student.objects.get(id=id)
    student.delete()
    return redirect('view_students')

