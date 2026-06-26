from django.contrib import admin

from .models import (
    PlacementDrive,
    EligibleDepartment,
    ApplicationStatus,
    Application
)

admin.site.register(PlacementDrive)
admin.site.register(EligibleDepartment)
admin.site.register(ApplicationStatus)
admin.site.register(Application)