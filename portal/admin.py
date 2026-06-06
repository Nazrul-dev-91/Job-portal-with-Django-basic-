from django.contrib import admin
from portal.models import *

# Register your models here.
admin.site.register([UserModel,RecruiterModel,SkillModel,JobSeekerModel,JobPostModel,JobApplyModel])