from django import forms
from .models import Requirement

class RequirementForm(forms.ModelForm):
    class Meta:
        model = Requirement
        fields = ['title', 'description', 'priority']