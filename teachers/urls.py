from django.urls import path
from . import views

app_name = "teachers"

urlpatterns = [
    path("new/", views.teacher_create, name="create"),
]