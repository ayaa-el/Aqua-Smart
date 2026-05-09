from django.urls import path
from . import views

urlpatterns = [
    # Home & Dashboard
    path('',           views.home,      name='home'),
    path('signup/',    views.signup,    name='signup'),
    path('dashboard/', views.dashboard, name='dashboard'),

    # Bassins
    path('bassins/',                views.bassin_list,   name='bassin_list'),
    path('bassins/nouveau/',        views.bassin_create, name='bassin_create'),
    path('bassins/<int:pk>/',       views.bassin_detail, name='bassin_detail'),
    path('bassins/<int:pk>/edit/',  views.bassin_update, name='bassin_update'),
    path('bassins/<int:pk>/suppr/', views.bassin_delete, name='bassin_delete'),

    # Bacs de culture
    path('bacs/',                views.bac_list,   name='bac_list'),
    path('bacs/nouveau/',        views.bac_create, name='bac_create'),
    path('bacs/<int:pk>/edit/',  views.bac_update, name='bac_update'),
    path('bacs/<int:pk>/suppr/', views.bac_delete, name='bac_delete'),

    # Relevés
    path('releves/',         views.releve_list,   name='releve_list'),
    path('releves/nouveau/', views.releve_create, name='releve_create'),

    # Tâches
    path('taches/',                 views.tache_list,   name='tache_list'),
    path('taches/nouvelle/',        views.tache_create, name='tache_create'),
    path('taches/<int:pk>/toggle/', views.tache_toggle, name='tache_toggle'),
]