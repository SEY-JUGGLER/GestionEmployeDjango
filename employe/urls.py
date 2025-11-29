from django.contrib import admin
from django.urls import path
from . import views 

urlpatterns = [
    path("", views.list_employees, name="list_employees"),
    path("Ajouter/", views.ajout_employe, name="ajout_employe"),
    path("Modifier/<int:id>/", views.modifier_employe, name="modifier_employe"),
    path("Supprimer/<int:id>/", views.supprimer_employe, name="supprimer_employe"),
]