from django import forms
from .models import Student

class StudentsForm(forms.ModelForm):
    class Meta:
        model=Student
        fields=['name','age','classroom']
