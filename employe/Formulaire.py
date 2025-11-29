from django import forms
from .models import Employe 
class EmployeForm (forms.ModelForm):
   class Meta:
    model = Employe
    fields = ["nom", "email", "poste", "salaire"]
    widgets = {
        'nom': forms.TextInput(attrs={
            'class': 'input w-full',
            'placeholder': 'Donner votre nom'
        }),

         'email': forms.TextInput(attrs={
            'class': 'input w-full',
            'placeholder': 'Donner votre adresse Email'
        }),

         'salaire': forms.TextInput(attrs={
            'class': 'input w-full',
            'placeholder': 'Donner votre Salaire'
        }),

         'poste': forms.TextInput(attrs={
            'class': 'input w-full',
            'placeholder': 'Donner votre poste '
        }),
    }