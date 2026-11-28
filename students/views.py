def student_create(request):
    if request.method == "POST":
        form = StudentForm(request.POST)
        if form.is_valid():
            student = form.save()
            messages.success(request, "Étudiant inscrit.")
            return redirect("students:detail", id=student.id)
    else:
        form = StudentForm()
    return render(request, "students/student_form.html",
                  {"form": form, "title": "Inscrire un étudiant"})