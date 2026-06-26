from django.db import models


class Company(models.Model):

    name = models.CharField(max_length=100)

    location = models.CharField(max_length=100)

    website = models.URLField(blank=True)

    description = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name