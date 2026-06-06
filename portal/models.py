from django.db import models
from django.contrib.auth.models import AbstractUser

class UserModel(AbstractUser):
    USER_TYPES = [
        ('recruiter', 'Recruiter'),
        ('seeker', 'Job Seeker')
    ]
    display_name = models.CharField(max_length=50, null=True, blank=True)
    user_types = models.CharField(max_length=20, choices=USER_TYPES, blank=True)

    def __str__(self):
        return self.username

class RecruiterModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, related_name='recruiter', blank=True)
    name = models.CharField(max_length=50, null=True, blank=True)
    company_name = models.CharField(max_length=50, null=True, blank=True)
    address = models.CharField(max_length=50, null=True, blank=True)
    contact = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(max_length=100, null=True, blank=True)
    logo = models.ImageField(upload_to='logo/', null=True, blank=True)

    def __str__(self):
        return self.name or self.user.username

class SkillModel(models.Model):
    name = models.CharField(max_length=50, unique=True)  # ডুপ্লিকেট স্কিল এড়াতে unique করা হয়েছে

    def __str__(self):
        return self.name

class JobSeekerModel(models.Model):
    user = models.OneToOneField(UserModel, on_delete=models.CASCADE, related_name='seeker', blank=True)
    name = models.CharField(max_length=50, null=True, blank=True)
    address = models.CharField(max_length=50, null=True, blank=True)
    contact = models.CharField(max_length=50, null=True, blank=True)
    email = models.EmailField(max_length=100, null=True, blank=True)
    skills_set = models.ManyToManyField(SkillModel, blank=True)
    resume = models.FileField(upload_to='resume/', null=True, blank=True)
    profile = models.ImageField(upload_to='profile/', null=True, blank=True)

    def __str__(self):
        return self.name or self.user.username

class JobPostModel(models.Model):
    CATEGORY = [
        ('full time', 'Full time'),
        ('part time', 'part time'),
        ('remote', 'Remote'),
        ('hybrid', 'Hybrid')
    ]
    user = models.ForeignKey(RecruiterModel, on_delete=models.CASCADE, null=True, blank=True)
    title = models.CharField(max_length=50, null=True, blank=True)
    company = models.CharField(max_length=50, null=True, blank=True)
    job_type = models.CharField(choices=CATEGORY, max_length=50, blank=True)
    number_of_openings = models.IntegerField(null=True, blank=True)
    short_description = models.CharField(max_length=100, null=True, blank=True)
    job_description = models.TextField(null=True, blank=True) 
    skills_set = models.ManyToManyField(SkillModel, blank=True)
    salary = models.CharField(max_length=50, null=True, blank=True)
    deadline = models.DateTimeField()

    def __str__(self):
        return self.title

class JobApplyModel(models.Model):
    STATUS = [
        ('pending', 'pending'),
        ('short listed', 'short listed'),
        ('hired', 'hired'),
        ('confirmed', 'confirmed')
    ]
    job_seeker = models.ForeignKey(JobSeekerModel, on_delete=models.CASCADE, related_name='applications', null=True, blank=True)
    job = models.ForeignKey(JobPostModel, on_delete=models.CASCADE, related_name='jobpost', null=True, blank=True)
    status = models.CharField(choices=STATUS, max_length=50, blank=True, default='pending')

    def __str__(self):
        return f"{self.job_seeker.name if self.job_seeker else 'Unknown'} - {self.job.title if self.job else 'Unknown'}"
