from django.db import IntegrityError
from django.shortcuts import render, redirect
from django.db.models import Q  
from .models import Student

def home(request):
    query = request.GET.get('search', '')  
    if query:
        
        students = Student.objects.filter(
            Q(name__icontains=query) | Q(roll_number__icontains=query)
        )
    else:
        students = Student.objects.all()

  
    if request.headers.get('Hx-Request') == 'true':
        return render(request, 'student_app/student_table_body.html', {'students': students})

    
    return render(request, 'student_app/home.html', {'students': students})


def add_student(request):
    if request.method == "POST":
        name = request.POST['name']
        roll_number = request.POST['roll_number']
        email = request.POST['email']
        course = request.POST['course']
        phone = request.POST['phone']
        dob = request.POST['date_of_birth']

        try:
            Student.objects.create(
                name=name,
                roll_number=roll_number,
                email=email,
                course=course,
                phone=phone,
                date_of_birth=dob
            )
            return redirect('home')
        except IntegrityError:
            return render(request, 'student_app/add_student.html', {
                'error': 'Roll number already exists! Please use a unique roll number.'
            })

    return render(request, 'student_app/add_student.html')


def edit_student(request, id):
    student = Student.objects.get(id=id)

    if request.method == "POST":
        student.name = request.POST['name']
        student.roll_number = request.POST['roll_number']
        student.email = request.POST['email']
        student.course = request.POST['course']
        student.phone = request.POST['phone']
        student.date_of_birth = request.POST['date_of_birth']

        try:
            student.save()
            return redirect('home')
        except IntegrityError:
            return render(request, 'student_app/edit_student.html', {
                'student': student,
                'error': 'Roll number already exists! Please use a unique roll number.'
            })

    return render(request, 'student_app/edit_student.html', {'student': student})


def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('home')
