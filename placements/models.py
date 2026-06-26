from django.db import models

from students.models import (
    StudentProfile,
    Department
)

from companies.models import Company

class PlacementDrive(models.Model):

    company = models.ForeignKey(
        Company,
        on_delete=models.CASCADE
    )

    role = models.CharField(max_length=100)

    package = models.DecimalField(
        max_digits=6,
        decimal_places=2
    )

    minimum_cgpa = models.DecimalField(
        max_digits=4,
        decimal_places=2
    )

    drive_date = models.DateField()

    deadline = models.DateField()

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.company.name} - {self.role}"
    


class EligibleDepartment(models.Model):

    drive = models.ForeignKey(
        PlacementDrive,
        on_delete=models.CASCADE
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    def __str__(self):
        return f"{self.drive.role} - {self.department.name}"
    

class ApplicationStatus(models.Model):

    name = models.CharField(max_length=50)

    def __str__(self):
        return self.name
    


class Application(models.Model):

    student = models.ForeignKey(
        StudentProfile,
        on_delete=models.CASCADE
    )

    drive = models.ForeignKey(
        PlacementDrive,
        on_delete=models.CASCADE
    )

    status = models.ForeignKey(
        ApplicationStatus,
        on_delete=models.CASCADE
    )

    applied_at = models.DateTimeField(auto_now_add=True)

    remarks = models.TextField(
        blank=True,
        null=True
    )

    def __str__(self):
        return f"{self.student.user.username} - {self.drive.role}"