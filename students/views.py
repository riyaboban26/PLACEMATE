from django.shortcuts import (
    render,
    redirect
)

from django.contrib.auth.decorators import login_required

from django.views.decorators.cache import never_cache

from .models import (
    StudentProfile,
    Notification
)

from .forms import StudentProfileForm

from placements.models import (
    PlacementDrive,
    Application,
    ApplicationStatus,
    EligibleDepartment
)

@login_required
@never_cache
def dashboard(request):

    student = StudentProfile.objects.get(
        user=request.user
    )

    # Eligible Drives

    eligible_drives = PlacementDrive.objects.filter(
        minimum_cgpa__lte=student.cgpa,
        eligibledepartment__department=
        student.department
    ).distinct()

    eligible_count = eligible_drives.count()

    # Applied Drives

    applied_drives = Application.objects.filter(
        student=student
    )

    applied_count = applied_drives.count()

    # Shortlisted

    shortlisted_count = applied_drives.filter(
        status__name='Shortlisted'
    ).count()

    # Selected

    selected_count = applied_drives.filter(
        status__name='Selected'
    ).count()

    # Latest Drives

    latest_drives = eligible_drives.order_by(
        '-drive_date'
    )[:5]

    # Unread Notifications

    unread_count = Notification.objects.filter(
        student=request.user,
        is_read=False
    ).count()

    return render(
        request,
        'students/dashboard.html',
        {
            'eligible_count':
                eligible_count,

            'applied_count':
                applied_count,

            'shortlisted_count':
                shortlisted_count,

            'selected_count':
                selected_count,

            'eligible_drives':
                eligible_drives,

            'latest_drives':
                latest_drives,

            'unread_count':
                unread_count
        }
    )


@login_required
@never_cache
def profile(request):

    student = StudentProfile.objects.get(
        user=request.user
    )

    unread_count = Notification.objects.filter(
        student=request.user,
        is_read=False
    ).count()

    return render(
        request,
        'students/profile.html',
        {
            'student': student,

            'unread_count':
                unread_count
        }
    )


@login_required
@never_cache
def eligible_drives(request):

    student = StudentProfile.objects.get(
        user=request.user
    )

    drives = PlacementDrive.objects.filter(
        minimum_cgpa__lte=student.cgpa,
        eligibledepartment__department=
        student.department
    ).distinct()

    applications = Application.objects.filter(
        student=student
    )

    status_map = {}

    for application in applications:

        status_map[
            application.drive.id
        ] = application.status.name

    unread_count = Notification.objects.filter(
        student=request.user,
        is_read=False
    ).count()

    return render(
        request,
        'students/eligible_drives.html',
        {
            'drives': drives,

            'applications':
                applications,

            'status_map':
                status_map,

            'unread_count':
                unread_count
        }
    )



@login_required
@never_cache
def apply_drive(request, drive_id):

    student = StudentProfile.objects.get(
        user=request.user
    )

    drive = PlacementDrive.objects.get(
        id=drive_id
    )

    already_applied = Application.objects.filter(
        student=student,
        drive=drive
    ).exists()

    if not already_applied:

        applied_status = ApplicationStatus.objects.get(
            name='Applied'
        )

        Application.objects.create(
            student=student,
            drive=drive,
            status=applied_status
        )

    return redirect('eligible_drives')


@login_required
@never_cache
def edit_profile(request):

    student = StudentProfile.objects.get(
        user=request.user
    )

    form = StudentProfileForm(
        instance=student
    )

    if request.method == 'POST':

        form = StudentProfileForm(
            request.POST,
            request.FILES,
            instance=student
        )

        if form.is_valid():

            form.save()

            return redirect('profile')

    unread_count = Notification.objects.filter(
        student=request.user,
        is_read=False
    ).count()

    return render(
        request,
        'students/edit_profile.html',
        {
            'form': form,

            'unread_count':
                unread_count
        }
    )


@login_required
@never_cache
def notifications(request):

    # Mark all unread notifications as read

    Notification.objects.filter(
        student=request.user,
        is_read=False
    ).update(
        is_read=True
    )

    # Get latest 5 notifications

    notifications = Notification.objects.filter(
        student=request.user
    ).order_by(
        '-created_at'
    )[:5]

    unread_count = Notification.objects.filter(
        student=request.user,
        is_read=False
    ).count()

    return render(
        request,
        'students/notifications.html',
        {
            'notifications': notifications,
            'unread_count': unread_count
        }
    )