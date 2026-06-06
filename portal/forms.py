from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import UserModel, RecruiterModel, JobSeekerModel, JobPostModel, SkillModel

class RegisterForm(UserCreationForm):
    class Meta:
        model = UserModel
        fields = ['username', 'display_name', 'user_types', 'email']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class AuthForm(AuthenticationForm):
    pass

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class RecruiterForm(forms.ModelForm): 
    class Meta:
        model = RecruiterModel
        fields = '__all__'
        exclude = ['user']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class JobSeekerForm(forms.ModelForm): 
    class Meta:
        model = JobSeekerModel
        fields = '__all__'
        exclude = ['user']
    
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class JobpostForm(forms.ModelForm): 
    class Meta:
        model = JobPostModel
        fields = '__all__'
        exclude = ['user']
        widgets = {
            'deadline': forms.DateTimeInput(attrs={'type': 'datetime-local'})
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'

class SkillModelForm(forms.ModelForm): 
    class Meta:
        model = SkillModel
        fields = '__all__'

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
