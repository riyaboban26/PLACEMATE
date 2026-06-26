from django import forms

from .models import StudentProfile


from django import forms

from .models import StudentProfile


class StudentProfileForm(forms.ModelForm):

    class Meta:

        model = StudentProfile

        fields = [
            'department',
            'cgpa',
            'phone',
            'skills',
            'resume'
        ]

        widgets = {

            # Department

            'department': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            # CGPA

            'cgpa': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.1',
                    'placeholder':
                        'Enter CGPA'
                }
            ),

            # Phone

            'phone': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder':
                        'Enter phone number'
                }
            ),

            # Skills

            'skills': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder':
                        'Python, Django, SQL'
                }
            ),

            # Resume

            'resume': forms.ClearableFileInput(
                attrs={
                    'class': 'form-control'
                }
            )

        }

    # Phone Validation

    def clean_phone(self):

        phone = self.cleaned_data['phone']

        if not phone.isdigit():

            raise forms.ValidationError(
                'Phone number must contain only digits.'
            )

        if len(phone) != 10:

            raise forms.ValidationError(
                'Phone number must be 10 digits.'
            )

        return phone

    # CGPA Validation

    def clean_cgpa(self):

        cgpa = self.cleaned_data['cgpa']

        if cgpa < 0 or cgpa > 10:

            raise forms.ValidationError(
                'CGPA must be between 0 and 10.'
            )

        return cgpa