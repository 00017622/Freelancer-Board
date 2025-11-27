from django.db import models
from users.models import CustomUser

class Category(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'

class Region(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = 'Region'
        verbose_name_plural = 'Regions'

class Job(models.Model):
    JOB_TYPE_CHOICES = [
        ('full_time', 'Full-time'),
        ('part_time', 'Part-time'),
        ('internship', 'Internship'),
        ('freelance', 'Freelance'),
    ]

    EXPERIENCE_LEVELS = [
        ('no_exp', 'No experience'),
        ('1_3', '1–3 years'),
        ('3_5', '3–5 years'),
        ('5_plus', '5+ years'),
    ]

    WORK_FORMAT_CHOICES = [
        ('remote', 'Remote'),
        ('office', 'Office'),
        ('hybrid', 'Hybrid'),
    ]

    PAY_PERIOD = [
        ('monthly', 'Monthly'),
        ('weekly', 'Weekly'),
        ('project', 'Per project'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField()

    budget = models.DecimalField(max_digits=10, decimal_places=2)
    pay_period = models.CharField(max_length=20, choices=PAY_PERIOD, default='monthly')

    category = models.ForeignKey(Category, on_delete=models.SET_NULL, null=True)
    region = models.ForeignKey(Region, on_delete=models.SET_NULL, null=True)

    job_type = models.CharField(max_length=20, choices=JOB_TYPE_CHOICES, default='full_time')
    experience = models.CharField(max_length=10, choices=EXPERIENCE_LEVELS, default='no_exp')
    work_format = models.CharField(max_length=10, choices=WORK_FORMAT_CHOICES, default='office')

    created_by = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'employer'})
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name = 'Job'
        verbose_name_plural = 'Jobs'

class Application(models.Model):
    STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('rejected', 'Rejected'),
    )

    job = models.ForeignKey(Job, on_delete=models.CASCADE, related_name='applications')
    freelancer = models.ForeignKey(CustomUser, on_delete=models.CASCADE, limit_choices_to={'role': 'freelancer'})
    cover_letter = models.TextField()
    file = models.FileField(upload_to='applications/', null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.freelancer.username} -> {self.job.title} ({self.status})"

    class Meta:
        verbose_name = 'Application'
        verbose_name_plural = 'Applications'