from django.shortcuts import render, redirect
from django.contrib.auth import login
from .forms import CustomUserRegistrationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from jobs.models import Job
from .models import FreelancerProfile, EmployerProfile, Company, Favorite
from .forms import FreelancerProfileForm, EmployerProfileForm, CompanyForm


def register(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        form = CustomUserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)

            if user.role == "freelancer":
                return redirect('create_freelancer_profile')
            elif user.role == "employer":
                return redirect('create_employer_profile')

            return redirect('/')
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = CustomUserRegistrationForm()

    return render(request, 'users/register.html', {'form': form})


def user_login(request):
    if request.user.is_authenticated:
        return redirect('/')

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')

        if not username or not password:
            messages.error(request, "Please fill in both fields.")
            return render(request, 'users/login.html')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            if user.role == "freelancer":
                if not FreelancerProfile.objects.filter(user=user).exists():
                    return redirect('create_freelancer_profile')
                else:
                    return redirect('freelancer_dashboard')

            if user.role == "employer":
                if not EmployerProfile.objects.filter(user=user).exists():
                    return redirect('create_employer_profile')
                else:
                    return redirect('employer_dashboard')

            return redirect('/')
        else:
            messages.error(request, "Invalid username or password.")
            return render(request, 'users/login.html')

    return render(request, 'users/login.html')

def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('/')


@login_required
def create_freelancer_profile(request):
    if request.user.role != "freelancer":
        return redirect("/")

    if hasattr(request.user, "freelancerprofile"):
        return redirect("edit_freelancer_profile")

    if request.method == "POST":
        form = FreelancerProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, "Profile created successfully!")
            return redirect("freelancer_dashboard")
    else:
        form = FreelancerProfileForm()

    return render(request, "users/create_freelancer_profile.html", {"form": form})


@login_required
def edit_freelancer_profile(request):
    if request.user.role != "freelancer":
        return redirect("/")

    profile = get_object_or_404(FreelancerProfile, user=request.user)

    if request.method == "POST":
        form = FreelancerProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("freelancer_dashboard")
    else:
        form = FreelancerProfileForm(instance=profile)

    return render(request, "users/edit_freelancer_profile.html", {"form": form})


@login_required
def create_employer_profile(request):
    if request.user.role != "employer":
        return redirect("/")

    if hasattr(request.user, "employerprofile"):
        return redirect("edit_employer_profile")

    if request.method == "POST":
        form = EmployerProfileForm(request.POST)
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            messages.success(request, "Profile created successfully!")
            return redirect("employer_dashboard")
    else:
        form = EmployerProfileForm()

    return render(request, "users/employer_profile_form.html", {"form": form})


@login_required
def edit_employer_profile(request):
    if request.user.role != "employer":
        return redirect("/")

    profile = get_object_or_404(EmployerProfile, user=request.user)

    if request.method == "POST":
        form = EmployerProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, "Profile updated successfully!")
            return redirect("employer_dashboard")
    else:
        form = EmployerProfileForm(instance=profile)

    return render(request, "users/employer_profile_form.html", {"form": form})


@login_required
def create_company(request):
    if request.user.role != "employer":
        messages.error(request, "Only employers can create a company.")
        return redirect("/")

    profile = getattr(request.user, "employerprofile", None)
    if not profile:
        messages.warning(request, "Create your employer profile first.")
        return redirect("create_employer_profile")

    if profile.company:
        messages.info(request, "You already have a company. You can edit it here.")
        return redirect("edit_company", company_id=profile.company.id)

    if request.method == "POST":
        form = CompanyForm(request.POST)
        if form.is_valid():
            company = form.save()
            profile.company = company
            profile.save()
            messages.success(request, "Company created and linked to your profile!")
            return redirect("employer_dashboard")
    else:
        form = CompanyForm()

    return render(request, "users/company_form.html", {
        "form": form,
        "is_edit": False,
    })


@login_required
def edit_company(request, company_id):
    if request.user.role != "employer":
        messages.error(request, "Only employers can edit a company.")
        return redirect("/")

    profile = getattr(request.user, "employerprofile", None)
    if not profile or not profile.company:
        messages.warning(request, "You are not linked to any company yet.")
        return redirect("create_company")

    company = get_object_or_404(Company, id=company_id)

    if profile.company_id != company.id:
        messages.error(request, "You cannot edit a company that is not yours.")
        return redirect("employer_dashboard")

    if request.method == "POST":
        form = CompanyForm(request.POST, instance=company)
        if form.is_valid():
            form.save()
            messages.success(request, "Company updated successfully!")
            return redirect("employer_dashboard")
    else:
        form = CompanyForm(instance=company)

    return render(request, "users/company_form.html", {
        "form": form,
        "is_edit": True,
    })

@login_required
def toggle_favorite(request, job_id):
    if request.user.role != "freelancer":
        messages.error(request, "Only freelancers can save jobs.")
        return redirect(request.META.get("HTTP_REFERER", "/"))

    job = get_object_or_404(Job, id=job_id)

    favorite, created = Favorite.objects.get_or_create(user=request.user, job=job)

    if not created:
        favorite.delete()
        messages.info(request, "Job removed from saved list.")
    else:
        messages.success(request, "Job added to saved list")

    return redirect(request.META.get("HTTP_REFERER", "/"))