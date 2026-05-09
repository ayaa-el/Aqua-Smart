from django.contrib import admin
from .models import Bassin, BacCulture, ReleveQualite, Tache

@admin.register(Bassin)
class BassinAdmin(admin.ModelAdmin):
    list_display = ('nom', 'espece_poisson', 'nombre', 'biomasse', 'en_alerte')
    search_fields = ('nom', 'espece_poisson')

@admin.register(BacCulture)
class BacCultureAdmin(admin.ModelAdmin):
    list_display = ('identifiant', 'variete_plante', 'stade_croissance', 'bassin_lie')
    list_filter = ('variete_plante', 'stade_croissance')

@admin.register(ReleveQualite)
class ReleveQualiteAdmin(admin.ModelAdmin):
    list_display = ('bassin', 'ph', 'nitrates_mg_l', 'nitrites_mg_l', 'temperature', 'date', 'statut')
    list_filter = ('bassin', 'date')

@admin.register(Tache)
class TacheAdmin(admin.ModelAdmin):
    list_display = ('titre', 'type_tache', 'bassin', 'date_prevue', 'faite')
    list_filter = ('type_tache', 'faite', 'date_prevue')
