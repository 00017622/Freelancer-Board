from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.

class Company(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True, null=True)
    region = models.ForeignKey('jobs.Region', on_delete=models.SET_NULL, null=True)
    website = models.URLField(blank=True, null=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Company'
        verbose_name_plural = 'Companies'

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('freelancer', 'Freelancer'),
        ('employer', 'Employer'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='freelancer')

    def __str__(self):
        return f"{self.username} ({self.role})"
    
    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'


class FreelancerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    speciality = models.CharField(max_length=100)
    skills = models.TextField()
    experience_years = models.PositiveIntegerField(default=0)
    
    def __str__(self):
        return f"{self.user.username} Freelancer Profile"
    
    class Meta:
        verbose_name = 'FreelancerProfile'
        verbose_name_plural = 'FreelancerProfiles'


class EmployerProfile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    company = models.ForeignKey(Company, on_delete=models.SET_NULL, null=True, blank=True)
    position = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.user.username} ({self.company or 'No Company'})"

    class Meta:
        verbose_name = 'Employer Profile'
        verbose_name_plural = 'Employer Profiles'


class Favorite(models.Model):
    user = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'freelancer'})
    job = models.ForeignKey('jobs.Job', on_delete=models.CASCADE)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'job')

    def __str__(self):
        return f"{self.user.username} {self.job.title}"