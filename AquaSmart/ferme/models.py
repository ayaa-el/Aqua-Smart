from django.db import models
from django.utils import timezone


class Bassin(models.Model):
    ESPECE_CHOICES = [
        ('truite',  'Truite'),
        ('tilapia', 'Tilapia'),
        ('carpe',   'Carpe'),
        ('autre',   'Autre'),
    ]

    nom            = models.CharField(max_length=100, verbose_name="Nom du bassin")
    espece_poisson = models.CharField(max_length=50, choices=ESPECE_CHOICES, verbose_name="Espèce")
    nombre         = models.PositiveIntegerField(verbose_name="Nombre de poissons")
    poids_moyen    = models.FloatField(verbose_name="Poids moyen (kg)", default=0.5)
    volume_eau     = models.FloatField(verbose_name="Volume d'eau (L)")
    date_creation  = models.DateField(default=timezone.now, verbose_name="Date de création")

    def __str__(self):
        return f"{self.nom} ({self.get_espece_poisson_display()})"

    @property
    def biomasse(self):
        return self.nombre * self.poids_moyen

    def dernier_releve(self):
        return self.relevequalite_set.order_by('-date').first()

    @property
    def en_alerte(self):
        releve = self.dernier_releve()
        if releve:
            return releve.nitrates_mg_l > 50 or releve.ph < 6.5 or releve.ph > 8.5
        return False

    class Meta:
        verbose_name = "Bassin"
        verbose_name_plural = "Bassins"
        ordering = ['nom']


class BacCulture(models.Model):
    VARIETE_CHOICES = [
        ('salade',  'Salade'),
        ('basilic', 'Basilic'),
        ('tomate',  'Tomate'),
        ('menthe',  'Menthe'),
        ('autre',   'Autre'),
    ]
    STADE_CHOICES = [
        ('semis',      'Semis'),
        ('croissance', 'Croissance'),
        ('mature',     'Mature'),
        ('recolte',    'Prêt à récolter'),
    ]

    identifiant      = models.CharField(max_length=50, unique=True, verbose_name="Identifiant")
    variete_plante   = models.CharField(max_length=50, choices=VARIETE_CHOICES, verbose_name="Variété")
    stade_croissance = models.CharField(max_length=20, choices=STADE_CHOICES, default='semis', verbose_name="Stade")
    date_semis       = models.DateField(verbose_name="Date de semis")
    bassin_lie       = models.ForeignKey(Bassin, on_delete=models.CASCADE,
                                         related_name='bacs', verbose_name="Bassin lié")

    def __str__(self):
        return f"{self.identifiant} – {self.get_variete_plante_display()}"

    class Meta:
        verbose_name = "Bac de culture"
        verbose_name_plural = "Bacs de culture"
        ordering = ['identifiant']


class ReleveQualite(models.Model):
    bassin        = models.ForeignKey(Bassin, on_delete=models.CASCADE,
                                      related_name='relevequalite_set', verbose_name="Bassin")
    ph            = models.FloatField(verbose_name="pH")
    nitrates_mg_l = models.FloatField(verbose_name="Nitrates (mg/L)")
    nitrites_mg_l = models.FloatField(verbose_name="Nitrites (mg/L)", default=0)
    temperature   = models.FloatField(verbose_name="Température (°C)")
    date          = models.DateTimeField(default=timezone.now, verbose_name="Date du relevé")
    notes         = models.TextField(blank=True, verbose_name="Notes")

    @property
    def statut(self):
        if self.nitrates_mg_l > 50 or self.nitrites_mg_l > 1 or not (6.5 <= self.ph <= 8.5):
            return 'alerte'
        return 'equilibre'

    def __str__(self):
        return f"Relevé {self.bassin.nom} – {self.date.strftime('%d/%m/%Y %H:%M')}"

    class Meta:
        verbose_name = "Relevé qualité"
        verbose_name_plural = "Relevés qualité"
        ordering = ['-date']


class Tache(models.Model):
    TYPE_CHOICES = [
        ('nourrissage', 'Nourrissage'),
        ('nettoyage',   'Nettoyage filtre'),
        ('recolte',     'Récolte'),
        ('autre',       'Autre'),
    ]

    titre      = models.CharField(max_length=200, verbose_name="Titre")
    type_tache = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type")
    bassin     = models.ForeignKey(Bassin, on_delete=models.SET_NULL, null=True, blank=True,
                                   related_name='taches', verbose_name="Bassin concerné")
    date_prevue = models.DateTimeField(verbose_name="Date prévue")
    faite      = models.BooleanField(default=False, verbose_name="Effectuée")
    notes      = models.TextField(blank=True, verbose_name="Notes")

    def __str__(self):
        return f"{self.titre} – {self.date_prevue.strftime('%d/%m/%Y')}"

    class Meta:
        verbose_name = "Tâche"
        verbose_name_plural = "Tâches"
        ordering = ['date_prevue']