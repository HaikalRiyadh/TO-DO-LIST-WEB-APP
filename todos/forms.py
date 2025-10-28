
from django import forms
from .models import Project

class ProjectForm(forms.ModelForm):
    class Meta:
        model = Project
        fields = ['title', 'description', 'is_done']
        widgets = {
            'description': forms.Textarea(attrs={'rows':3}),
        }
