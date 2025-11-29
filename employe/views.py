from django.shortcuts import render, redirect, get_object_or_404

#importation des models
from .models import Employe


#Importation du formulaire 
from .Formulaire import EmployeForm

#Fontion pour afficher la liste des employées
def list_employees(request):

    employees= Employe.objects.all() #recuperation de tous les employes du model Employe

#renvoyer la liste des employes a la template/employe/list_employees.html
    return render(request, 'employe/list_employees.html', {'employees': employees})


# Fonction pour Ajouter des employées
def ajout_employe(request):
    if request.method == 'POST':
        form = EmployeForm(request.POST or None)
        if form.is_valid():
            form.save()
            return redirect('list_employees')
    else:
        form = EmployeForm()
    return render(request, "employe/formulaire.html", {'form': form})

def modifier_employe(request, id) :
# get_object_404 permet de chercher un objet dans la base de donnee s'il ne le trouve pas il renvoie 404
    employe= get_object_or_404(Employe, id=id)

    #recupere la formulaire en le remplissant par defaut
    form = EmployeForm(request.POST or None, instance=employe)
    if form.is_valid() :
        form.save()
    return render(request, "employe/formulaire.html", {'form': form})

# Fonction pour supprimer un employée
def supprimer_employe(request, id):
    employe = get_object_or_404(Employe, id=id)
    if request.method == 'POST':
        employe.delete()
        return redirect('list_employees')
    return render(request, 'employe/confirmer_supprime.html', {'employe': employe})