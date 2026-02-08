from django.urls import path

from garden import views

app_name = "garden"

urlpatterns = [
    path("taman/shop/", views.shop, name="shop"),
    path("taman/shop/buy/<int:item_id>/", views.buy_item, name="buy_item"),
    path("taman/", views.dashboard, name="dashboard"),
    path("taman/checkin/", views.checkin_submit, name="checkin"),
    path("taman/quest/<int:quest_id>/toggle/", views.quest_toggle, name="quest_toggle"),
]
