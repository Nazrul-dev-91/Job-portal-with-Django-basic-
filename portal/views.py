from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import *
from .forms import *

# Home & Auth
def HomePage(req):
    return render(req, 'base/home.html')

def RegisterPage(req):
    if req.method == 'POST':
        form = RegisterForm(req.POST)
        if form.is_valid():
            form.save()
            messages.success(req, 'Registered Successfully')
            return redirect('login')
    else:
        form = RegisterForm()
    context = {'form': form, 'title': 'Registration Form', 'btn_primary': 'Register'}
    return render(req, 'base/authform.html', context)

def LoginPage(req):
    if req.method == 'POST':
        form = AuthForm(req, data=req.POST)
        if form.is_valid():
            user = form.get_user()
            login(req, user)
            messages.success(req, 'Logged in Successfully')
            return redirect('dashboard')
    else:
        form = AuthForm()
    context = {'form': form, 'title': 'Login Form', 'btn_primary': 'Login'}
    return render(req, 'base/authform.html', context)

def LogoutPage(req):
    logout(req)
    messages.success(req, 'Logged out successfully!')
    return redirect('login')

# Dashboard (With Skill Search & Public Access)
def DashboardPage(req):
    search = req.GET.get('query')
    if search:
        data = JobPostModel.objects.filter(
            Q(title__icontains=search) | 
            Q(job_type__icontains=search) |          
            Q(skills_set__name__icontains=search)  
        ).distinct()
    else:
        data = JobPostModel.objects.all()
    context = {'data': data}
    return render(req, 'pages/dashboard.html', context)

# Profiles
@login_required
def RecruiterProfilePage(req):
    try:
        recruiter = RecruiterModel.objects.get(user=req.user)
    except RecruiterModel.DoesNotExist:
        recruiter = RecruiterModel.objects.create(user=req.user)
    if req.method == 'POST':
        form = RecruiterForm(req.POST, req.FILES, instance=recruiter)
        if form.is_valid():
            form.save()
            messages.success(req, 'Profile Updated Successfully')
            return redirect('dashboard')
    else:
        form = RecruiterForm(instance=recruiter)
    context = {'form': form, 'form_title': 'Recruiter Update Form', 'btn': 'Update'}
    return render(req, 'base/baseform.html', context)

@login_required
def JobSeekerProfilePage(req):
    try:
        seeker = JobSeekerModel.objects.get(user=req.user)
    except JobSeekerModel.DoesNotExist:
        seeker = JobSeekerModel.objects.create(user=req.user)
    if req.method == 'POST':
        form = JobSeekerForm(req.POST, req.FILES, instance=seeker)
        if form.is_valid():
            form.save()
            messages.success(req, 'Profile Updated Successfully')
            return redirect('dashboard')
    else:
        form = JobSeekerForm(instance=seeker)
    context = {'form': form, 'form_title': 'Job Seeker Update Form', 'btn': 'Update'}
    return render(req, 'base/baseform.html', context)

# --- Skill Management (Add & Delete) ---
@login_required
def SkillPage(req):
    try:
        recruiter = RecruiterModel.objects.get(user=req.user)
    except RecruiterModel.DoesNotExist:
        recruiter = RecruiterModel.objects.create(user=req.user)

    if req.user.user_types == 'recruiter':
        if req.method == 'POST':
            form = SkillModelForm(req.POST)
            if form.is_valid():
                form.save() 
                messages.success(req, 'Skill added successfully!')
                return redirect('skill')
        else:
            form = SkillModelForm()
        
        all_skills = SkillModel.objects.all() 
        context = {
            'form': form,
            'form_title': 'Add New Skill',
            'btn': 'Add Skill',
            'skills': all_skills
        }
        return render(req, 'base/baseform.html', context)
    
    return redirect('dashboard')

@login_required
def SkillDeletePage(req, id):
    try:
        skill = SkillModel.objects.get(id=id)
        skill.delete()
        messages.success(req, 'Skill deleted successfully!')
    except SkillModel.DoesNotExist:
        pass
    return redirect('skill')

#Job Posts
@login_required
def JobPostPage(req):
    try:
        recruiter = RecruiterModel.objects.get(user=req.user)
        
        if not recruiter.name or not recruiter.company_name:
            messages.error(req, 'Please update your profile details (Name & Company) before posting a job!')
            return redirect('recruiter')
        
    except RecruiterModel.DoesNotExist:
        messages.error(req, 'Please create your profile before posting a job.')
        recruiter = RecruiterModel.objects.create(user=req.user)
        return redirect('recruiter')
    
    if req.user.user_types == 'recruiter':
        if req.method == 'POST':
            form = JobpostForm(req.POST, req.FILES)
            if form.is_valid():
                data = form.save(commit=False)
                data.user = recruiter
                data.save()
                form.save_m2m() 
                messages.success(req, 'Job posted successfully')
                return redirect('dashboard')
        else:
            form = JobpostForm()
        context = {'form': form, 'form_title': 'Post a Job', 'btn': 'Post'}
        return render(req, 'base/baseform.html', context)
    return redirect('dashboard')

@login_required
def JobEditPostPage(req, id):
    try:
        job_post = JobPostModel.objects.get(id=id)
        if req.method == 'POST':
            form = JobpostForm(req.POST, req.FILES, instance=job_post)
            if form.is_valid():
                form.save()
                messages.success(req, 'Job updated successfully')
                return redirect('dashboard')
        else:
            form = JobpostForm(instance=job_post)
        context = {'form': form, 'form_title': 'Edit Job Post', 'btn': 'Update'}
        return render(req, 'base/baseform.html', context)
    except JobPostModel.DoesNotExist:
        return redirect('dashboard')

@login_required
def JobDeletePostPage(req, id):
    try:
        job = JobPostModel.objects.get(id=id)
        job.delete()
    except JobPostModel.DoesNotExist:
        pass
    return redirect('dashboard')

# Apply & Viewing 
def JobViewPage(req, id):
    try:
        job = JobPostModel.objects.get(id=id)
        return render(req, 'pages/jobview.html', {'data': job})
    except JobPostModel.DoesNotExist:
        return redirect('dashboard')

@login_required  
def JobApplyPage(req, id): 
    try:
        job = JobPostModel.objects.get(id=id)
        seeker = JobSeekerModel.objects.get(user=req.user)

        if not seeker.name or not seeker.contact:
            messages.error(req, 'Please update your Seeker profile details (Name & Contact) before applying!')
            return redirect('seeker')
            
        if req.user.user_types == 'seeker':
            apply_data, created = JobApplyModel.objects.get_or_create(job=job, job_seeker=seeker)
            if created:
                messages.success(req, 'Applied successfully!')
            else:
                messages.info(req, 'You have already applied for this job.')
    
    except (JobSeekerModel.DoesNotExist, JobPostModel.DoesNotExist):
        messages.error(req, 'Profile or Job not found!')
        return redirect('seeker')
                
    return redirect('dashboard')

def ApplicantsPage(req, id):
    try:
        job = JobPostModel.objects.get(id=id)
        data = JobApplyModel.objects.filter(job=job)
        return render(req, 'pages/applicants.html', {'applicants': data, 'job': job})
    except JobPostModel.DoesNotExist:
        return redirect('dashboard')
    
@login_required
def ChangeApplicantStatusPage(req, id):
    try:
        application = JobApplyModel.objects.get(id=id)
        
        if req.user.user_types == 'recruiter' and req.method == 'POST':
            new_status = req.POST.get('status')
            application.status = new_status
            application.save()
            messages.success(req, f"Status updated to '{new_status}' successfully!")
            return redirect('applicant', id=application.job.id)
            
    except (JobApplyModel.DoesNotExist, AttributeError):
        messages.error(req, "Application not found or action unauthorized.")
        
    return redirect('dashboard')


@login_required
def ApplicationsPage(req):
    try:
        seeker = JobSeekerModel.objects.get(user=req.user)
        data = JobApplyModel.objects.filter(job_seeker=seeker)
        return render(req, 'pages/applications.html', {'applications': data})
    except JobSeekerModel.DoesNotExist:
        return redirect('dashboard')
