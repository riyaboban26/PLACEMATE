from django.db import models
from django.contrib.auth.models import User



class Department(models.Model):

    name = models.CharField(max_length=100)

    def __str__(self):
        return self.name
    

    
class StudentProfile(models.Model):

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE
    )

    department = models.ForeignKey(
        Department,
        on_delete=models.CASCADE
    )

    cgpa = models.DecimalField(
        max_digits=4,
        decimal_places=2
    )

    phone = models.CharField(max_length=15)

    skills = models.TextField()

    resume = models.FileField(
        upload_to='resumes/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.user.username
    

class Notification(models.Model):

    student = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    message = models.TextField()

    is_read = models.BooleanField(
        default=False
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.student.username