from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from .models import Employe
from .forms import EmployeForm

# def liste_employe(request):
#     employes = Employe.objects.all()
#     return render(request,'employe/list.html', {'employes':employes})

def liste_employe(request):
    query = request.GET.get('q')  # Récupère le texte saisi par l'utilisateur
    if query:
        # Recherche sur plusieurs champs : nom, email ou poste
        employes = Employe.objects.filter(
            Q(nom__icontains=query) |
            Q(email__icontains=query) |
            Q(poste__icontains=query)
        )
    else:
        employes = Employe.objects.all()
    
    return render(request, 'employe/list.html', {'employes': employes, 'query': query})



def Ajouter_employe(request):
    form = EmployeForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('liste_employe')
    return render(request, 'employe/formulaire.html', {'form': form})


def Modifier_employe(request, id):
    employe = get_object_or_404(Employe, id=id)
    form = EmployeForm(request.POST or None, instance=employe)
    if form.is_valid():
        form.save()
        return redirect('liste_employe')
    return render(request, 'employe/formulaire.html', {'form': form})

def supprimer_employe(request, id):
    employe = get_object_or_404(Employe, id=id)
    if request.method == 'POST':
        employe.delete()
        return redirect('liste_employe')
    return render(request, 'employe/confirmer_suppression.html', {'employe': employe})
