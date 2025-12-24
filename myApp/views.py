from django.shortcuts import render
from myApp.models import *

def HomePage(request):
    data=StudentModel.objects.all()
    data2=TeacherModel.objects.all()
    context={
        "students":data,
        "teachers":data2,
    }
    return render(request, "home.html", context)



def StudentPage(request):
    cities=StudentModel.objects.values_list("City", flat=True).distinct()
    selected_city=request.GET.get("City")
    if selected_city:
        students=StudentModel.objects.filter(City=selected_city)
    else:
        students=StudentModel.objects.all()

    context={
        "students":students,
        "cities":cities,
        "selected_city":selected_city,
    }
    return render(request, "student.html", context)



def TeacherPage(request):

    subjects=TeacherModel.objects.values_list("Subject", flat=True).distinct()
    selected_subjects=request.GET.get("Subject")

    if selected_subjects:
        teachers=TeacherModel.objects.filter(Subject=selected_subjects)
    else:
        teachers=TeacherModel.objects.all()
    context={
        "teachers":teachers,
        "subjects":subjects,
        "selected_subjects":selected_subjects
    }
    return render(request, "teacher.html", context)