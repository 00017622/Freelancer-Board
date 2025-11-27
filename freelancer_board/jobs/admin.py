from django.contrib import admin
from .models import Category, Job, Application, Region


# ================= CATEGORY / REGION =================

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")          # show id & name
    search_fields = ("name",)              # search by name
    ordering = ("name",)                   # order alphabetically


@admin.register(Region)
class RegionAdmin(admin.ModelAdmin):
    list_display = ("id", "name")
    search_fields = ("name",)
    ordering = ("name",)


# ================= JOB (ADVANCED) =================

class ApplicationInline(admin.TabularInline):
    """Show job applications inside job page"""
    model = Application
    extra = 0
    readonly_fields = ("freelancer", "cover_letter", "file", "status", "created_at")


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "category", "region", "job_type", "budget", "created_by", "created_at")
    list_filter = ("category", "region", "job_type", "experience", "work_format")
    search_fields = ("title", "description", "created_by__username")
    readonly_fields = ("created_at",)
    date_hierarchy = "created_at"  # filter by months/years
    autocomplete_fields = ("category", "region")
    inlines = [ApplicationInline]

    fieldsets = (
        ("Basics", {"fields": ("title", "description", "category", "region")}),
        ("Employment Details", {"fields": ("job_type", "experience", "work_format", "pay_period")}),
        ("Payment", {"fields": ("budget",)}),
        ("Publisher", {"fields": ("created_by",)}),
        ("Timing", {"fields": ("created_at",)}),
    )

    def get_queryset(self, request):
        """Optimize: select related to reduce queries"""
        return super().get_queryset(request).select_related("category", "region", "created_by")


# ================= APPLICATION (ADVANCED) =================

@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "freelancer", "status", "created_at")
    list_filter = ("status", "job__category", "job__region")
    search_fields = ("job__title", "freelancer__username", "cover_letter")
    readonly_fields = ("created_at",)
    autocomplete_fields = ("job", "freelancer")

    actions = ["mark_as_accepted", "mark_as_rejected"]

    @admin.action(description="Mark selected applications as accepted")
    def mark_as_accepted(self, request, queryset):
        queryset.update(status="accepted")

    @admin.action(description="Mark selected applications as rejected")
    def mark_as_rejected(self, request, queryset):
        queryset.update(status="rejected")
