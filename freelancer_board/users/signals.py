# from django.db.models.signals import post_save
# from django.dispatch import receiver
# from .models import CustomUser, FreelancerProfile, EmployerProfile

# @receiver(post_save, sender=CustomUser)
# def create_user_profile(sender, instance, created, **kwargs):
#     if created:
#         if instance.role == "freelancer":
#             FreelancerProfile.objects.create(user=instance)
#         elif instance.role == "employer":
#             EmployerProfile.objects.create(user=instance)