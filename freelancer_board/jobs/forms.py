from django import forms
from .models import Job

class JobForm(forms.ModelForm):
    class Meta:
        model = Job
        fields = [
            'title', 'description', 'category', 'region', 'budget',
            'pay_period', 'job_type', 'experience', 'work_format'
        ]
        
        widgets = {
            'title': forms.TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Enter job title'
            }),
            'description': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Describe the job responsibilities, skills, etc...'
            }),
            'category': forms.Select(attrs={'class': 'form-select'}),
            'region': forms.Select(attrs={'class': 'form-select'}),
            'budget': forms.NumberInput(attrs={
                'class': 'form-control',
                'placeholder': 'e.g. 250.00'
            }),
            'pay_period': forms.Select(attrs={'class': 'form-select'}),
            'job_type': forms.Select(attrs={'class': 'form-select'}),
            'experience': forms.Select(attrs={'class': 'form-select'}),
            'work_format': forms.Select(attrs={'class': 'form-select'}),
        }