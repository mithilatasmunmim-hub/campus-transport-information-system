
from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import StudentProfile


class StudentRegistrationForm(UserCreationForm):

    email = forms.EmailField(required=True)
    full_name = forms.CharField(max_length=100)
    student_id = forms.CharField(max_length=30)
    department = forms.CharField(max_length=100)
    phone = forms.CharField(max_length=20)

    class Meta:
        model = User
        fields = ['username', 'email']

    def clean_student_id(self):
        student_id = self.cleaned_data['student_id']

        if StudentProfile.objects.filter(student_id=student_id).exists():
            raise forms.ValidationError(
                "This student ID is already registered."
            )

        return student_id

    def save(self, commit=True):
        user = super().save(commit=False)

        user.email = self.cleaned_data['email']

        if commit:
            user.save()

            StudentProfile.objects.create(
                user=user,
                full_name=self.cleaned_data['full_name'],
                student_id=self.cleaned_data['student_id'],
                department=self.cleaned_data['department'],
                phone=self.cleaned_data['phone']
            )

        return user
