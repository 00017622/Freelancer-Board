from django.urls import path
from .views import *

urlpatterns = [
    path('register/', register, name='register'),
    path('login/', user_login, name='login'),
    path('logout/', user_logout, name='logout'),
    path('profile/create/', create_freelancer_profile, name='create_freelancer_profile'),
    path('profile/edit/', edit_freelancer_profile, name='edit_freelancer_profile'),
   path('employer/profile/create/', create_employer_profile, name='create_employer_profile'),
path('employer/profile/edit/', edit_employer_profile, name='edit_employer_profile'),

path('company/create/', create_company, name='create_company'),
    path('company/<int:company_id>/edit/', edit_company, name='edit_company'),

    path('favorite/<int:job_id>/', toggle_favorite, name='toggle_favorite'),
]