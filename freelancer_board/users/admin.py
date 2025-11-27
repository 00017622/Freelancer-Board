from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.utils.safestring import mark_safe
from .models import CustomUser, Company, FreelancerProfile, EmployerProfile


# ====================== COMPANY ADMIN ======================
@admin.register(Company)
class CompanyAdmin(admin.ModelAdmin):
    list_display = ('name', 'region', 'website')
    list_filter = ('region',)
    search_fields = ('name',)
    ordering = ('name',)


# ====================== CUSTOM USER ADMIN ======================
@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):
    model = CustomUser
    list_display = ('username', 'email', 'role', 'is_staff', 'is_superuser')
    list_filter = ('role', 'is_staff', 'is_active')
    search_fields = ('username', 'email')

    fieldsets = UserAdmin.fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )
    add_fieldsets = UserAdmin.add_fieldsets + (
        ('Role Information', {'fields': ('role',)}),
    )


# ====================== FREELANCER PROFILE ADMIN ======================
@admin.register(FreelancerProfile)
class FreelancerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'speciality', 'experience_years')
    search_fields = ('user__username', 'speciality')
    list_filter = ('speciality',)
    autocomplete_fields = ('user',)


# ====================== EMPLOYER PROFILE ADMIN ======================
@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'company', 'position')
    search_fields = ('user__username', 'company__name')
    list_filter = ('company',)
    autocomplete_fields = ('user', 'company')
