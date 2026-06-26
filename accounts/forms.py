from django import forms

from django.contrib.auth.models import User

from students.models import Department

import re


class RegisterForm(forms.ModelForm):

    # First Name

    first_name = forms.CharField(

        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter first name'
            }
        )

    )

    # Username

    username = forms.CharField(

        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter username'
            }
        )

    )

    # Email

    email = forms.EmailField(

        widget=forms.EmailInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter email'
            }
        )

    )

    # Password

    password = forms.CharField(

        min_length=6,

        widget=forms.PasswordInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter password'
            }
        )

    )

    # Department

    department = forms.ModelChoiceField(

        queryset=Department.objects.all(),

        widget=forms.Select(
            attrs={
                'class': 'form-select'
            }
        )

    )

    # CGPA

    cgpa = forms.DecimalField(

        max_digits=4,
        decimal_places=2,

        widget=forms.NumberInput(
            attrs={
                'class': 'form-control',
                'step': '0.1',
                'placeholder': 'Enter CGPA'
            }
        )

    )

    # Phone

    phone = forms.CharField(

        max_length=10,

        widget=forms.TextInput(
            attrs={
                'class': 'form-control',
                'placeholder': 'Enter phone number'
            }
        )

    )

    # Skills

    skills = forms.CharField(

        widget=forms.Textarea(
            attrs={
                'class': 'form-control',
                'rows': 3,
                'placeholder': 'Python, Django, SQL'
            }
        )

    )

    class Meta:

        model = User

        fields = [
            'first_name',
            'username',
            'email',
            'password'
        ]

    # FIRST NAME VALIDATION

    def clean_first_name(self):

        first_name = self.cleaned_data['first_name']

        if not first_name.isalpha():

            raise forms.ValidationError(
                "Name must contain alphabets only."
            )

        return first_name

    # PHONE VALIDATION

    def clean_phone(self):

        phone = self.cleaned_data['phone']

        if not phone.isdigit():

            raise forms.ValidationError(
                "Phone number must contain digits only."
            )

        if len(phone) != 10:

            raise forms.ValidationError(
                "Phone number must be exactly 10 digits."
            )

        return phone

    # CGPA VALIDATION

    def clean_cgpa(self):

        cgpa = self.cleaned_data['cgpa']

        if cgpa < 0 or cgpa > 10:

            raise forms.ValidationError(
                "CGPA must be between 0 and 10."
            )

        return cgpa

    # USERNAME VALIDATION

    def clean_username(self):

        username = self.cleaned_data['username']

        if User.objects.filter(
            username=username
        ).exists():

            raise forms.ValidationError(
                "Username already exists."
            )

        return username

    # EMAIL VALIDATION

    def clean_email(self):

        email = self.cleaned_data['email']

        if User.objects.filter(
            email=email
        ).exists():

            raise forms.ValidationError(
                "Email already registered."
            )

        return email

    # PASSWORD VALIDATION

    def clean_password(self):

        password = self.cleaned_data['password']

        if len(password) < 6:

            raise forms.ValidationError(
                "Password must contain at least 6 characters."
            )

        return password