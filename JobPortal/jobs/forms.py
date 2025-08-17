from django.forms import ModelForm
from django import forms
from .models import JobPost,JobApplication

class JobPostingForm(ModelForm):
    class Meta:
        model = JobPost
        fields =  ['company_name','job_title','job_description','location','salary','job_type','deadline']

class JobApplicationForm(ModelForm):
    class Meta:
        model = JobApplication
        fields = '__all__'