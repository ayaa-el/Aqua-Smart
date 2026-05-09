from django import forms
from .models import Bassin, BacCulture, ReleveQualite, Tache


class BassinForm(forms.ModelForm):
    class Meta:
        model = Bassin
        fields = ['nom', 'espece_poisson', 'nombre', 'poids_moyen', 'volume_eau', 'date_creation']
        widgets = {
            'date_creation': forms.DateInput(attrs={'type': 'date'}),
        }


class BacCultureForm(forms.ModelForm):
    class Meta:
        model = BacCulture
        fields = ['identifiant', 'variete_plante', 'stade_croissance', 'date_semis', 'bassin_lie']
        widgets = {
            'date_semis': forms.DateInput(attrs={'type': 'date'}),
        }


class ReleveQualiteForm(forms.ModelForm):
    class Meta:
        model = ReleveQualite
        fields = ['bassin', 'ph', 'nitrates_mg_l', 'nitrites_mg_l', 'temperature', 'notes']
        widgets = {
            'notes': forms.Textarea(attrs={'rows': 3}),
        }


class TacheForm(forms.ModelForm):
    class Meta:
        model = Tache
        fields = ['titre', 'type_tache', 'bassin', 'date_prevue', 'faite', 'notes']
        widgets = {
            'date_prevue': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
            'notes': forms.Textarea(attrs={'rows': 3}),
        }