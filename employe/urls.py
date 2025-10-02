
from django.urls import path, include
from . import views

urlpatterns = [
     path('',views.liste_employe,name='liste_employe' ),
     path('ajouter/',views.Ajouter_employe,name='ajouter_employe' ),
     path('modifier/<int:id>/', views.Modifier_employe, name='modifier_employe'),
     path('supprimer/<int:id>/', views.supprimer_employe, name='supprimer_employe'),
]
