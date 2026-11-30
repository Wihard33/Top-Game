from django.urls import path
from . import views

app_name = "games"

urlpatterns = [
    path("", views.game_list, name="index"),
    path("game/<slug:slug>/", views.game_detail, name="detail"),
]