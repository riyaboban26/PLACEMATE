from django.urls import path

from . import views

urlpatterns = [

    path('admin-dashboard/',
         views.admin_dashboard,
         name='admin_dashboard'),

    path('companies/',
         views.companies,
         name='companies'),

    path('add-company/',
         views.add_company,
         name='add_company'),

    path('drives/',
         views.drives,
         name='drives'),

    path('add-drive/',
         views.add_drive,
         name='add_drive'),

    path('applications/',
        views.applications,
        name='applications'
    ),

    path(
        'update-status/<int:application_id>/<int:status_id>/',
        views.update_status,
        name='update_status'
    ),

    path('students/',
        views.students,
        name='students'
    ),

    path(
         'reports/',
          views.reports,
          name='reports'
     ),

     path('download-reports/',
          views.download_reports,
          name='download_reports'
     ),

     path('export-csv/',
          views.export_csv,
          name='export_csv'
     ),

]