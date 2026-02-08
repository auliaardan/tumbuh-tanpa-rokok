from django.urls import path

from learn import views

app_name = "learn"

urlpatterns = [
    path("belajar/", views.hub, name="hub"),
    path("belajar/<slug:slug>/", views.module_detail, name="module"),
    path("belajar/<slug:slug>/quiz/", views.quiz_submit, name="quiz_submit"),
]
