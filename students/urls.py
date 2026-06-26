from django.urls import path

from . import views

urlpatterns = [

    path('dashboard/',
         views.dashboard,
         name='student_dashboard'),

    path('profile/',
         views.profile,
         name='profile'),

    path('eligible-drives/',
         views.eligible_drives,
         name='eligible_drives'),


    path('apply/<int:drive_id>/',
        views.apply_drive,
        name='apply_drive'),

    path('edit-profile/',
        views.edit_profile,
        name='edit_profile'
    ),

     path('notifications/',
          views.notifications,
          name='notifications'
     ),

]