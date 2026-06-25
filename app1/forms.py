from django import forms

from app1.models import Student

class Student_form(forms.ModelForm):
    class Meta:
        model = Student
        fields = '__all__'

class Student_delete_form(forms.Form):
    user_name= forms.CharField(max_length=100)
    user_password=forms.CharField(max_length=100)
   
