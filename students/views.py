from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import Student
from .forms import StudentForm

def student_list(request):
    students = Student.objects.all()
    return render(request, "students/student_list.html", {"students": students})

def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, "Étudiant inscrit.")
            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm()
    return render(request, "students/student_form.html", {"form": form, "title": "Inscrire un étudiant"})

def student_detail(request, id):
    student = get_object_or_404(Student, id=id)
    return render(request, "students/student_detail.html", {"student": student})

def students_by_class(request, classe):
    students = Student.objects.filter(classe=classe)
    return render(request, "students/student_list.html", {"students": students, "classe": classe})

def student_update(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            messages.success(request, "Étudiant modifié.")
            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm(instance=student)
    return render(request, "students/student_form.html",
                  {"form": form, "title": "Modifier un étudiant"})

def student_delete(request, id):
    student = get_object_or_404(Student, id=id)
    if request.method == "POST":
        student.delete()
        messages.success(request, "Étudiant supprimé.")
        return redirect("students:list")
    return render(request, "students/student_confirm_delete.html",
                  {"student": student})