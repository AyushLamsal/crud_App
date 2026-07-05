from django.shortcuts import render, redirect, get_object_or_404
from .models import Student


# CREATE
def add_student(request):
    
    message = None
    if request.method == 'POST':
        name = request.POST['name']
        age = request.POST['age']
        Student.objects.create(name=name, age=age)
        message = "Student added successfully!"
    return render(request, 'add_student.html', {'message': message})
     #here the message is passed to the template to display the success message after adding a student.
     #the message variable is initialized as None, and if the request method is POST, it is updated with the success message. 
     #if the request method is GET, the message variable remains None, and no message is displayed in the template.


# READ
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


# UPDATE
def edit_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    if request.method == 'POST':
        student.name = request.POST['name']
        student.age = request.POST['age']
        student.save()
        return redirect('student_list')
    return render(request, 'edit_student.html', {'student': student})


# DELETE
def delete_student(request, pk):
    student = get_object_or_404(Student, pk=pk)
    student.delete()
    return redirect('student_list')