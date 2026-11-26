from django.http import HttpResponse

def student_list(request):
    return HttpResponse("<h1>Liste des etudiants</h1><p>Ca marche !</p>")