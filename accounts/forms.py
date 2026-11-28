from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from .models import InternshipRequest


class InternshipRequestForm(forms.ModelForm):

    class Meta:
        model = InternshipRequest

        fields = [
            'company_name',
            'position',
        ]


class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = CustomUser

        fields = [
            'username',
            'email',
            'student_id',
            'faculty',
        ]