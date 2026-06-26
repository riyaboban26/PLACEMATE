from django import forms

from .models import (
    PlacementDrive,
    EligibleDepartment
)

from students.models import Department


class PlacementDriveForm(forms.ModelForm):

    class Meta:

        model = PlacementDrive

        fields = [
            'company',
            'role',
            'package',
            'minimum_cgpa',
            'drive_date',
            'deadline',
            'description'
        ]

        widgets = {

            # Company Dropdown

            'company': forms.Select(
                attrs={
                    'class': 'form-select'
                }
            ),

            # Role

            'role': forms.TextInput(
                attrs={
                    'class': 'form-control',
                    'placeholder':
                        'Enter role'
                }
            ),

            # Package

            'package': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'placeholder':
                        'Enter package in LPA'
                }
            ),

            # Minimum CGPA

            'minimum_cgpa': forms.NumberInput(
                attrs={
                    'class': 'form-control',
                    'step': '0.1',
                    'placeholder':
                        'Enter minimum CGPA'
                }
            ),

            # Drive Date

            'drive_date': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            # Deadline

            'deadline': forms.DateInput(
                attrs={
                    'type': 'date',
                    'class': 'form-control'
                }
            ),

            # Description

            'description': forms.Textarea(
                attrs={
                    'class': 'form-control',
                    'rows': 4,
                    'placeholder':
                        'Enter drive description'
                }
            )

        }

class EligibleDepartmentForm(forms.Form):

    departments = forms.ModelMultipleChoiceField(
        queryset=Department.objects.all(),

        widget=forms.CheckboxSelectMultiple
    )