from django.urls import path

from logs import views

app_name = "logs"

urlpatterns = [
    path("logs/", views.logs_view, name="home"),
]
