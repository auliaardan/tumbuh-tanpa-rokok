from django.urls import path

from core import views

app_name = "core"

urlpatterns = [
    path("", views.home, name="home"),
    path("sos/", views.craving_sos, name="sos"),
    path("sos/log/", views.craving_log, name="sos_log"),
    path("withdrawal/", views.withdrawal, name="withdrawal"),
]
