from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import User

class CustomUserCreationForm(UserCreationForm):
    class Meta(UserCreationForm.Meta):
        model = User
        fields = UserCreationForm.Meta.fields + (
            'student_id', 'prefix', 'first_name', 'last_name', 'nickname', 
            'email', 'phone', 'major', 'generation', 'role', 'profile_image'
        )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields:
            if field != 'profile_image':
                self.fields[field].widget.attrs.update({'class': 'form-control'})
            else:
                self.fields[field].widget.attrs.update({'class': 'form-control-file'})

    def clean_student_id(self):
        student_id = self.cleaned_data.get('student_id')
        role = self.cleaned_data.get('role')
        
        if role and role.name.lower() == 'student' and not student_id:
            raise forms.ValidationError('Student ID is required for students.')
            
        if student_id and User.objects.filter(student_id=student_id).exists():
            raise forms.ValidationError('This Student ID is already in use.')
            
        return student_id

    def clean_email(self):
        email = self.cleaned_data.get('email')
        if email and User.objects.filter(email=email).exists():
            raise forms.ValidationError('This email address is already in use.')
        return email
