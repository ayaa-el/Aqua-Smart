from django.contrib import admin
from .models import Bassin, BacCulture, ReleveQualite, Tache

@admin.register(Bassin)
class BassinAdmin(admin.ModelAdmin):
    list_display  = ['nom', 'espece_poisson', 'nombre', 'volume_eau', 'date_creation']
    list_filter   = ['espece_poisson']
    search_fields = ['nom']

@admin.register(BacCulture)
class BacCultureAdmin(admin.ModelAdmin):
    list_display  = ['identifiant', 'variete_plante', 'stade_croissance', 'bassin_lie', 'date_semis']
    list_filter   = ['variete_plante', 'stade_croissance']
    search_fields = ['identifiant']

@admin.register(ReleveQualite)
class ReleveQualiteAdmin(admin.ModelAdmin):
    list_display  = ['bassin', 'ph', 'nitrates_mg_l', 'nitrites_mg_l', 'temperature', 'date']
    list_filter   = ['bassin']
    ordering      = ['-date']

@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display  = ['titre', 'type_tache', 'bassin', 'date_prevue', 'faite']
    list_filter   = ['type_tache', 'faite']