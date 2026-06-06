from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('',HomePage,name='home'),
    path('login/',LoginPage,name='login'),
    path('register/',RegisterPage,name='register'),
    path('logout/',LogoutPage,name='logout'),
    path('recruiter/',RecruiterProfilePage,name='recruiter'),
    path('seeker/',JobSeekerProfilePage,name='seeker'),
    path('skill/',SkillPage,name='skill'),
    path('skill/delete/<int:id>/', SkillDeletePage, name='skill_delete'),
    path('dashboard/',DashboardPage,name='dashboard'),
    path('post/',JobPostPage,name='post'),
    path('edit/<int:id>/',JobEditPostPage,name='edit'),
    path('delete/<int:id>/',JobDeletePostPage,name='delete'),
    path('view/<int:id>/',JobViewPage,name='view'),
    path('apply/<int:id>/',JobApplyPage,name='apply'),
    path('applicant/<int:id>/',ApplicantsPage,name='applicant'),
    path('applicant/status/<int:id>/', ChangeApplicantStatusPage, name='change_status'),
    path('application/',ApplicationsPage,name='application'),
]+static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
