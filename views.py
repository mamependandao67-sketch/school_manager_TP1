from django.shortcuts import render
from django.http import Http404

# Données temporaires
STUDENTS = [
    {"id": 1, "first_name": "Awa", "last_name": "Diop", "classe": "L1", "active": True},
    {"id": 2, "first_name": "Moussa", "last_name": "Fall", "classe": "L2", "active": True},
    {"id": 3, "first_name": "Fatou", "last_name": "Ndiaye", "classe": "L1", "active": False},
    {"id": 4, "first_name": "Ibrahima", "last_name": "Sow", "classe": "L3", "active": True},
]

def student_list(request):
    context = {"students": STUDENTS}
    return render(request, "students/student_list.html", context)

def student_detail(request, id):
    for student in STUDENTS:
        if student["id"] == id:
            context = {"student": student}
            return render(request, "students/student_detail.html", context)
    raise Http404("Étudiant introuvable")