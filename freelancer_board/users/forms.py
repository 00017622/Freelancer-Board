from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser, FreelancerProfile, EmployerProfile, Company

class CustomUserRegistrationForm(UserCreationForm):
    ROLE_CHOICES = [
        ('freelancer', 'Freelancer'),
        ('employer', 'Employer')
    ]
    
    role = forms.ChoiceField(choices=ROLE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))
    
    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'role', 'password1', 'password2']
        
        widgets = {
            'username': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
        }


class FreelancerProfileForm(forms.ModelForm):
    class Meta:
        model = FreelancerProfile
        fields = ["speciality", "skills", "experience_years"]
        widgets = {
            "speciality": forms.TextInput(attrs={"class": "form-control"}),
            "skills": forms.Textarea(attrs={"class": "form-control", "rows": 4}),
            "experience_years": forms.NumberInput(attrs={"class": "form-control"}),
        }

class EmployerProfileForm(forms.ModelForm):
    class Meta:
        model = EmployerProfile
        fields = ['company', 'position']
        widgets = {
            "company": forms.Select(attrs={"class": "form-select"}),
            "position": forms.TextInput(attrs={"class": "form-control"}),
        }


class CompanyForm(forms.ModelForm):
    class Meta:
        model = Company
        fields = ["name", "description", "region", "website"]
        widgets = {
            "name": forms.TextInput(attrs={
                "class": "form-control",
                "placeholder": "Company name"
            }),
            "description": forms.Textarea(attrs={
                "class": "form-control",
                "rows": 4,
                "placeholder": "Short description of the company"
            }),
            "region": forms.Select(attrs={
                "class": "form-select"
            }),
            "website": forms.URLInput(attrs={
                "class": "form-control",
                "placeholder": "https://company.com"
            }),
        }