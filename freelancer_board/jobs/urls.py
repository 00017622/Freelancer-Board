from django.urls import path
from .views import *

urlpatterns = [
    path('', job_list, name='job_list'),
    path('add/', add_job, name='add_job'),
    path('apply/<int:job_id>/', apply_to_job, name='apply_to_job'),
    path('job/<int:job_id>/', job_detail, name='job_detail'),
]