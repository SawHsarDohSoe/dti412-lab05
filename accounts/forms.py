from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser
from .models import InternshipRequest



class InternshipRequestForm(forms.ModelForm):

    class Meta:
        model = InternshipRequest
        fields = ['company_name', 'position']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })


class CustomUserCreationForm(UserCreationForm):

    class Meta:
        model = CustomUser
        fields = ['username', 'email', 'student_id', 'faculty']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.widget.attrs.update({
                'class': 'form-control'
            })
