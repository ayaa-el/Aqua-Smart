from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.contrib.auth.decorators import login_required, user_passes_test
from django.contrib.auth.forms import UserCreationForm
from django.db.models import Q
from .models import Bassin, BacCulture, ReleveQualite, Tache
from .forms import BassinForm, BacCultureForm, ReleveQualiteForm, TacheForm


def is_admin(user):
    return user.is_staff

# ── LANDING PAGE ──────────────────────────────────────────────────────────────
def home(request):
    if request.user.is_authenticated:
        return redirect('dashboard')
    return render(request, 'ferme/home.html')


def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Compte créé avec succès ! Vous pouvez maintenant vous connecter.")
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'ferme/signup.html', {'form': form})


# ── DASHBOARD ──────────────────────────────────────────────────────────────────
@login_required
def dashboard(request):
    bassins   = Bassin.objects.all()
    alertes   = [b for b in bassins if b.en_alerte]
    taches    = Tache.objects.filter(faite=False).order_by('date_prevue')[:5]
    derniers  = ReleveQualite.objects.select_related('bassin').order_by('-date')[:5]

    # Logique simplifiée pour le template
    system_stable = len(alertes) == 0
    statut_classe = "bg-gray-soft text-gray" if system_stable else "bg-alert-soft text-alert"
    progress_width = "95" if system_stable else "40"
    equilibre_texte = "STABLE" if system_stable else "DÉSÉQUILIBRÉ"
    
    # Styles calculés pour éviter les erreurs d'IDE dans le HTML
    progress_style = f"width: {progress_width}%"
    gradient_style = "background: linear-gradient(135deg, var(--deep-green) 0%, var(--primary-green) 100%);"

    context = {
        'nb_bassins':       bassins.count(),
        'nb_bacs':          BacCulture.objects.count(),
        'nb_alertes':       len(alertes),
        'bassins_alerte':   alertes,
        'taches_a_faire':   taches,
        'derniers_releves': derniers,
        'system_stable':    system_stable,
        'statut_classe':    statut_classe,
        'equilibre_texte':  equilibre_texte,
        'progress_width':   progress_width,
        'progress_style':   progress_style,
        'gradient_style':   gradient_style,
    }
    return render(request, 'ferme/dashboard.html', context)


# ── BASSINS ────────────────────────────────────────────────────────────────────
@login_required
def bassin_list(request):
    q       = request.GET.get('q', '')
    bassins = Bassin.objects.all()
    if q:
        bassins = bassins.filter(Q(nom__icontains=q) | Q(espece_poisson__icontains=q))
    if request.GET.get('alerte') == '1':
        bassins = [b for b in bassins if b.en_alerte]
    return render(request, 'ferme/bassin_list.html', {'bassins': bassins, 'q': q})


@login_required
def bassin_detail(request, pk):
    bassin  = get_object_or_404(Bassin, pk=pk)
    releves = bassin.relevequalite_set.order_by('-date')[:10]
    bacs    = bassin.bacs.all()
    taches  = bassin.taches.filter(faite=False)
    return render(request, 'ferme/bassin_detail.html',
                  {'bassin': bassin, 'releves': releves, 'bacs': bacs, 'taches': taches})


@user_passes_test(is_admin)
def bassin_create(request):
    form = BassinForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Bassin créé avec succès !")
        return redirect('bassin_list')
    return render(request, 'ferme/form.html', {'form': form, 'titre': 'Nouveau Bassin'})


@user_passes_test(is_admin)
def bassin_update(request, pk):
    bassin = get_object_or_404(Bassin, pk=pk)
    form   = BassinForm(request.POST or None, instance=bassin)
    if form.is_valid():
        form.save()
        messages.success(request, "Bassin mis à jour !")
        return redirect('bassin_detail', pk=pk)
    return render(request, 'ferme/form.html', {'form': form, 'titre': f'Modifier {bassin.nom}'})


@user_passes_test(is_admin)
def bassin_delete(request, pk):
    bassin = get_object_or_404(Bassin, pk=pk)
    if request.method == 'POST':
        bassin.delete()
        messages.success(request, "Bassin supprimé.")
        return redirect('bassin_list')
    return render(request, 'ferme/confirm_delete.html', {'objet': bassin})


# ── BACS DE CULTURE ────────────────────────────────────────────────────────────
@login_required
def bac_list(request):
    q    = request.GET.get('q', '')
    bacs = BacCulture.objects.select_related('bassin_lie').all()
    if q:
        bacs = bacs.filter(Q(identifiant__icontains=q) | Q(variete_plante__icontains=q))
    return render(request, 'ferme/bac_list.html', {'bacs': bacs, 'q': q})


@user_passes_test(is_admin)
def bac_create(request):
    form = BacCultureForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Bac de culture ajouté !")
        return redirect('bac_list')
    return render(request, 'ferme/form.html', {'form': form, 'titre': 'Nouveau Bac de Culture'})


@user_passes_test(is_admin)
def bac_update(request, pk):
    bac  = get_object_or_404(BacCulture, pk=pk)
    form = BacCultureForm(request.POST or None, instance=bac)
    if form.is_valid():
        form.save()
        messages.success(request, "Bac mis à jour !")
        return redirect('bac_list')
    return render(request, 'ferme/form.html', {'form': form, 'titre': f'Modifier {bac.identifiant}'})


@user_passes_test(is_admin)
def bac_delete(request, pk):
    bac = get_object_or_404(BacCulture, pk=pk)
    if request.method == 'POST':
        bac.delete()
        messages.success(request, "Bac supprimé.")
        return redirect('bac_list')
    return render(request, 'ferme/confirm_delete.html', {'objet': bac})


# ── RELEVÉS QUALITÉ ────────────────────────────────────────────────────────────
@login_required
def releve_list(request):
    releves = ReleveQualite.objects.select_related('bassin').order_by('-date')
    return render(request, 'ferme/releve_list.html', {'releves': releves})


@login_required
def releve_create(request):
    form = ReleveQualiteForm(request.POST or None, initial={'bassin': request.GET.get('bassin')})
    if form.is_valid():
        form.save()
        messages.success(request, "Relevé enregistré !")
        return redirect('releve_list')
    return render(request, 'ferme/form.html', {'form': form, 'titre': 'Nouveau Relevé'})


# ── TÂCHES ─────────────────────────────────────────────────────────────────────
@login_required
def tache_list(request):
    taches = Tache.objects.select_related('bassin').order_by('date_prevue')
    return render(request, 'ferme/tache_list.html', {'taches': taches})


@login_required
def tache_create(request):
    form = TacheForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, "Tâche planifiée !")
        return redirect('tache_list')
    return render(request, 'ferme/form.html', {'form': form, 'titre': 'Nouvelle Tâche'})


@login_required
def tache_toggle(request, pk):
    tache = get_object_or_404(Tache, pk=pk)
    tache.faite = not tache.faite
    tache.save()
    return redirect('tache_list')