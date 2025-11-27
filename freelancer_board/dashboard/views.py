from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from jobs.models import Application, Job
from users.models import FreelancerProfile, CustomUser, Favorite
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages

@login_required
def freelancer_dashboard(request):
    if request.user.role != 'freelancer':
        return render(request, "403.html", status=403)

    applications_count = Application.objects.filter(freelancer=request.user).count()

    saved_jobs = Favorite.objects.filter(user=request.user).count()

    profile_views = 0

    profile = getattr(request.user, "freelancerprofile", None)

    return render(request, "dashboards/freelancer_dashboard.html", {
        "profile": profile,
        "applications_count": applications_count,
        "profile_views": profile_views,
        "saved_jobs": saved_jobs,
    })

@login_required
def employer_dashboard(request):
    if request.user.role != "employer":
        return render(request, "403.html", status=403)

    profile = getattr(request.user, "employerprofile", None)

    if not profile or not profile.company:
        return render(request, "dashboards/employer_dashboard.html", {
            "profile": profile,
            "total_jobs": 0,
            "total_applications": 0,
            "pending_applications": 0,
        })

    company_users = CustomUser.objects.filter(
        employerprofile__company=profile.company,
        role="employer"
    )

    company_jobs = Job.objects.filter(created_by__in=company_users)

    total_jobs = company_jobs.count()
    total_applications = Application.objects.filter(job__in=company_jobs).count()
    pending_applications = Application.objects.filter(job__in=company_jobs, status='pending').count()

    return render(request, "dashboards/employer_dashboard.html", {
        "profile": profile,
        "total_jobs": total_jobs,
        "total_applications": total_applications,
        "pending_applications": pending_applications,
    })

@login_required
def applications_list(request):
    if request.user.role != 'employer':
        return render(request, "403.html", status=403)

    profile = getattr(request.user, "employerprofile", None)
    if not profile or not profile.company:
        messages.warning(request, "You must add your company to view applications.")
        return redirect("edit_employer_profile")

    company = profile.company

    apps = Application.objects.filter(
        job__created_by__employerprofile__company=company
    ).order_by('-created_at')

    return render(request, "dashboards/applications_list.html", {"applications": apps})

@login_required
def update_application_status(request, app_id):
    if request.user.role != 'employer':
        return render(request, "403.html", status=403)

    profile = getattr(request.user, "employerprofile", None)
    if not profile or not profile.company:
        messages.error(request, "You must add a company to manage applications.")
        return redirect("edit_employer_profile")

    app = get_object_or_404(
        Application,
        id=app_id,
        job__created_by__employerprofile__company=profile.company
    )

    new_status = request.GET.get("status")
    if new_status in ["pending", "accepted", "rejected"]:
        app.status = new_status
        app.save()
        messages.success(request, f"Application marked as {new_status.capitalize()}")

    return redirect("applications_list")

@login_required
def freelancer_applications(request):
    if request.user.role != "freelancer":
        return render(request, "403.html", status=403)

    apps = Application.objects.filter(freelancer=request.user).order_by('-created_at')

    return render(request, "dashboards/freelancer_applications.html", {
        "applications": apps
    })

@login_required
def saved_jobs(request):
    if request.user.role != "freelancer":
        return render(request, "403.html", status=403)

    favorites = Favorite.objects.filter(user=request.user).select_related("job")

    return render(request, "dashboards/saved_jobs.html", {
        "favorites": favorites,
    })