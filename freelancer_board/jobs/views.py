from django.shortcuts import render
from .models import *
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.http import HttpResponseForbidden
from .forms import JobForm
from django.contrib import messages
from django.shortcuts import get_object_or_404
from django.core.paginator import Paginator
from users.models import Favorite

def job_list(request):
    category_id = request.GET.get("category")
    query = request.GET.get("q")

    saved_ids = []

    if request.user.is_authenticated and request.user.role == "freelancer":
        saved_ids = list(
            Favorite.objects.filter(user=request.user).values_list('job_id', flat=True)
        )

    saved_jobs = len(saved_ids)

    jobs = Job.objects.all().order_by('-created_at')
    categories = Category.objects.all()

    if category_id:
        jobs = jobs.filter(category_id=category_id)

    if query:
        jobs = jobs.filter(title__icontains=query)

    paginator = Paginator(jobs, 6)
    page_number = request.GET.get("page")
    page_obj = paginator.get_page(page_number)

    applications_count = active_jobs_count = applications_received_count = new_applications_count = accepted_applications = 0

    if request.user.is_authenticated:
        if request.user.role == 'freelancer':
            applications_count = Application.objects.filter(
                freelancer=request.user
            ).count()

            accepted_applications = Application.objects.filter(
        freelancer=request.user, status="accepted"
    ).count()   

        elif request.user.role == 'employer':
            employer_profile = getattr(request.user, "employerprofile", None)

            if employer_profile and employer_profile.company:
                company = employer_profile.company

                employer_jobs = Job.objects.filter(
                    created_by__employerprofile__company=company
                )

                active_jobs_count = employer_jobs.count()

                applications_received_count = Application.objects.filter(
                    job__in=employer_jobs
                ).count()

                new_applications_count = Application.objects.filter(
                    job__in=employer_jobs, status="pending"
                ).count()

    return render(request, 'jobs/job_list.html', {
        'jobs': page_obj,
        'categories': categories,
        'selected_category': category_id,
        'query': query,
        'applications_count': applications_count,
        'active_jobs_count': active_jobs_count,
        'applications_received_count': applications_received_count,
        'new_applications_count': new_applications_count,
        'saved_ids': saved_ids,
        'saved_jobs': saved_jobs,
        'accepted_applications': accepted_applications,
    })

@login_required
def add_job(request):
    if request.user.role != 'employer':
        messages.error(request, "Only employers can post jobs!")
        return redirect('/')

    if request.method == 'POST':
        form = JobForm(request.POST)
        if form.is_valid():
            job = form.save(commit=False)
            job.created_by = request.user
            job.save()
            messages.success(request, "Job posted successfully!")
            return redirect('/')
    else:
        form = JobForm()

    return render(request, 'jobs/add_job.html', {'form': form})

@login_required
def apply_to_job(request, job_id):
    if request.user.role != 'freelancer':
        messages.error(request, "Only freelancers can apply.")
        return redirect('/')

    job = get_object_or_404(Job, id=job_id)

    if Application.objects.filter(job=job, freelancer=request.user).exists():
        messages.warning(request, "You already applied to this job.")
        return redirect('/')

    if request.method == "POST":
        cover = request.POST.get("cover_letter", "").strip()
        uploaded_file = request.FILES.get("file")

        if not cover:
            messages.error(request, "Cover letter cannot be empty.")
            return render(request, "jobs/apply_form.html", {"job": job})

        Application.objects.create(
            job=job,
            freelancer=request.user,
            cover_letter=cover,
            file=uploaded_file
        )

        messages.success(request, "Application sent successfully!")
        return redirect('/')

    return render(request, "jobs/apply_form.html", {"job": job})


def job_detail(request, job_id):
    job = get_object_or_404(Job, id=job_id)

    already_applied = False

    if request.user.is_authenticated and request.user.role == "freelancer":
        already_applied = Application.objects.filter(
            job=job,
            freelancer=request.user
        ).exists()

    similar_jobs = Job.objects.filter(
        category=job.category
    ).exclude(id=job.id)[:5]

    return render(request, 'jobs/job_detail.html', {
        'job': job,
        'similar_jobs': similar_jobs,
        'already_applied': already_applied,
    })
