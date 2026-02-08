from django.urls import path

from coach import views

app_name = "coach"

urlpatterns = [
    path("coach/", views.start, name="start"),
    path("coach/current/", views.current_step, name="current"),
    path("coach/submit/", views.submit, name="submit"),
    path("coach/triggers/add/", views.add_trigger, name="add_trigger"),
    path("coach/triggers/<int:trigger_id>/delete/", views.delete_trigger, name="delete_trigger"),
    path("coach/passport/print/", views.passport_print, name="passport_print"),
]
