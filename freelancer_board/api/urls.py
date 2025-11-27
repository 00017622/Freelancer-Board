from django.urls import path
from .views import (
     RegisterView, LoginView, MeView, CompanyListCreateView, CompanyDetailView, FreelancerProfileListCreateView,
       FreelancerProfileDetailView, EmployerProfileDetailView, EmployerProfileListCreateView, CategoryListCreateView, CategoryDetailView,
    RegionListCreateView, RegionDetailView,
    JobListCreateView, JobDetailView,
    ApplicationListCreateView, ApplicationDetailView)

urlpatterns = [
    path("auth/register/", RegisterView.as_view(), name="register_api"),
    path("auth/login/", LoginView.as_view(), name="login_api"),
    path("auth/me/", MeView.as_view(), name="me_api"),
    path("company/", CompanyListCreateView.as_view(), name="company-list"),
    path("company/<int:pk>/", CompanyDetailView.as_view(), name="company-detail"),
    path("freelancer/", FreelancerProfileListCreateView.as_view(), name="freelancer-list"),
    path("freelancer/<int:pk>/", FreelancerProfileDetailView.as_view(), name="freelancer-detail"),
    path("employer/", EmployerProfileListCreateView.as_view(), name="employer-list"),
    path("employer/<int:pk>/", EmployerProfileDetailView.as_view(), name="employer-detail"),
    path("category/", CategoryListCreateView.as_view(), name="category-list"),
    path("category/<int:pk>/", CategoryDetailView.as_view(), name="category-detail"),
    path("region/", RegionListCreateView.as_view(), name="region-list"),
    path("region/<int:pk>/", RegionDetailView.as_view(), name="region-detail"),
    path("job/", JobListCreateView.as_view(), name="job-list"),
    path("job/<int:pk>/", JobDetailView.as_view(), name="job-detail"),
    path("application/", ApplicationListCreateView.as_view(), name="application-list"),
    path("application/<int:pk>/", ApplicationDetailView.as_view(), name="application-detail"),
]
