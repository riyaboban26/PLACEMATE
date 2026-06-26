from django import forms

from .models import Company


from django import forms

from .models import Company


class CompanyForm(forms.ModelForm):

    class Meta:

        model = Company

        fields = [
            'name',
            'location',
            'website',
            'description'
        ]

        widgets = {

            # Company Name

            'name': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder':
                        'Enter company name'
                }
            ),

            # Location

            'location': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder':
                        'Enter company location'
                }
            ),

            # Website

            'website': forms.URLInput(
                attrs={
                    'class': 'form-control',
                    'placeholder':
                        'https://example.com'
                }
            ),

            # Description

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder':
                        'Enter company description'
                }
            )

        }