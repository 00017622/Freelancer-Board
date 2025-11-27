from django.urls import path
from .views import *

urlpatterns = [
    path('freelancer/', freelancer_dashboard, name='freelancer_dashboard'),
    path('employer/', employer_dashboard, name='employer_dashboard'),
    path('applications/', applications_list, name='applications_list'),
    path('applications/<int:app_id>/update/', update_application_status, name='update_application_status'),
    path('freelancer/applications/', freelancer_applications, name='freelancer_applications'),
    path("saved-jobs/", saved_jobs, name="saved_jobs"),
]
