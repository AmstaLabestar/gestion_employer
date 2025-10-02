from django import forms
from .models import Employe

# Classes CSS communes pour tous les champs
INPUT_CLASSES = (
    'peer w-full p-3 border border-gray-300 rounded-xl '
    'focus:outline-none focus:ring-4 focus:ring-blue-100 focus:border-blue-500 '
    'transition duration-300 ease-in-out'
)

class EmployeForm(forms.ModelForm):
    class Meta:
        model = Employe
        fields = ['nom', 'email', 'poste', 'salaire']
        widgets = {
            'nom': forms.TextInput(attrs={
                'class': INPUT_CLASSES,
                'placeholder': ' '  # On met un placeholder vide pour le floating label
            }),
            'email': forms.EmailInput(attrs={
                'class': INPUT_CLASSES,
                'placeholder': ' '
            }),
            'poste': forms.TextInput(attrs={
                'class': INPUT_CLASSES,
                'placeholder': ' '
            }),
            'salaire': forms.NumberInput(attrs={
                'class': INPUT_CLASSES,
                'placeholder': ' '
            }),
        }
