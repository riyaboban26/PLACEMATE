from django.core import paginator
from django.shortcuts import (
    render,
    redirect
)

from students.models import (
    StudentProfile,
    Notification
)

from django.db.models import Q

from django.contrib.auth.decorators import login_required

from django.views.decorators.cache import never_cache
from httpcore import request


from companies.models import Company

from django.core.paginator import Paginator

import csv

from django.http import HttpResponse


from django.db.models import Count

from students.models import (
    StudentProfile,
    Department
)

from .models import (
    PlacementDrive,
    EligibleDepartment,
    Application,
    ApplicationStatus
)

from .models import (
    PlacementDrive,
    EligibleDepartment,
    Application
)

from companies.forms import CompanyForm

from .forms import (
    PlacementDriveForm,
    EligibleDepartmentForm
)


@login_required
@never_cache
def admin_dashboard(request):

    if not request.user.is_staff:

        return redirect('student_dashboard')

    total_students = StudentProfile.objects.count()

    total_companies = Company.objects.count()

    total_drives = PlacementDrive.objects.count()

    total_applications = Application.objects.count()

    latest_drives = PlacementDrive.objects.order_by(
        '-drive_date'
    )[:5]

    return render(
        request,
        'admin_panel/dashboard.html',
        {
            'total_students': total_students,

            'total_companies': total_companies,

            'total_drives': total_drives,

            'total_applications': total_applications,

            'latest_drives': latest_drives
        }
    )

@login_required
@never_cache
def companies(request):

    companies = Company.objects.all()

    return render(request,
                  'admin_panel/companies.html',
                  {
                      'companies': companies
                  })


@login_required
@never_cache
def add_company(request):

    form = CompanyForm()

    if request.method == 'POST':

        form = CompanyForm(request.POST)

        if form.is_valid():

            form.save()

            return redirect('companies')

    return render(request,
                  'admin_panel/add_company.html',
                  {
                      'form': form
                  })


@login_required
@never_cache
def drives(request):

    query = request.GET.get('q')

    drives = PlacementDrive.objects.all()

    if query:

        drives = drives.filter(
        company__name__icontains=query
    )

    return render(request,
                  'admin_panel/drives.html',
                  {
                      'drives': drives
                  })


@login_required
@never_cache
def add_drive(request):

    drive_form = PlacementDriveForm()

    department_form = EligibleDepartmentForm()

    if request.method == 'POST':

        drive_form = PlacementDriveForm(request.POST)

        department_form = EligibleDepartmentForm(
            request.POST
        )

        if drive_form.is_valid() and department_form.is_valid():

            # Save drive

            drive = drive_form.save()

            # Selected departments

            departments = department_form.cleaned_data[
                'departments'
            ]

            # Save eligible departments

            for department in departments:

                EligibleDepartment.objects.create(

                    drive=drive,

                    department=department
                )

            # FIND ELIGIBLE STUDENTS

            eligible_students = StudentProfile.objects.filter(

                department__in=departments,

                cgpa__gte=drive.minimum_cgpa

            )

            # CREATE NOTIFICATIONS

            for student in eligible_students:

                Notification.objects.create(

                    student=student.user,

                    message=f"""
New Placement Drive Available:
{drive.company.name} -
{drive.role}
"""

                )

            return redirect('drives')

    return render(
        request,
        'admin_panel/add_drive.html',
        {
            'drive_form': drive_form,

            'department_form':
                department_form
        }
    )


@login_required
@never_cache
def applications(request):

    if not request.user.is_staff:

        return redirect('student_dashboard')

    applications = Application.objects.all()

    statuses = ApplicationStatus.objects.all()

    # SEARCH

    query = request.GET.get('q')

    if query:

        applications = applications.filter(

            Q(student__user__first_name__icontains=query) |

            Q(student__user__username__icontains=query) |

            Q(drive__company__name__icontains=query)

        )

    # STATUS FILTER

    status_filter = request.GET.get('status')

    if status_filter:

        applications = applications.filter(
            status_id=status_filter
        )

    # BULK STATUS UPDATE

    if request.method == 'POST':

        selected_applications = request.POST.getlist(
            'selected_applications'
        )

        bulk_status = request.POST.get(
            'bulk_status'
        )

        if selected_applications and bulk_status:

            Application.objects.filter(
                id__in=selected_applications
            ).update(
                status_id=bulk_status
            )

            return redirect('applications')

    return render(
        request,
        'admin_panel/applications.html',
        {
            'applications': applications,

            'statuses': statuses
        }
    )



@login_required
@never_cache
def update_status(
    request,
    application_id,
    status_id
):

    # Get application

    application = Application.objects.get(
        id=application_id
    )

    # Get selected status

    status = ApplicationStatus.objects.get(
        id=status_id
    )

    # Update status

    application.status = status

    application.save()

    # CREATE NOTIFICATION

    Notification.objects.create(

        student=application.student.user,

        message=f"""
Your application for
{application.drive.company.name}
has been updated to:
{status.name}
"""

    )

    return redirect('applications')


@login_required
@never_cache
def reports(request):

    if not request.user.is_staff:

        return redirect('student_dashboard')

    total_students = StudentProfile.objects.count()

    total_applications = Application.objects.count()

    selected_status = ApplicationStatus.objects.filter(
        name='Selected'
    ).first()

    rejected_status = ApplicationStatus.objects.filter(
        name='Rejected'
    ).first()

    selected_students = Application.objects.filter(
        status=selected_status
    ).count()

    rejected_students = Application.objects.filter(
        status=rejected_status
    ).count()

    # Placement Percentage

    placement_percentage = 0

    if total_students > 0:

        placement_percentage = (
            selected_students / total_students
        ) * 100

    # Department-wise Statistics

    department_stats = StudentProfile.objects.values(
        'department__name'
    ).annotate(
        total=Count('id')
    )

    # Company-wise Hiring

    company_stats = Application.objects.filter(
        status=selected_status
    ).values(
        'drive__company__name'
    ).annotate(
        total=Count('id')
    )

    return render(
        request,
        'admin_panel/reports.html',
        {
            'total_students': total_students,

            'total_applications': total_applications,

            'selected_students': selected_students,

            'rejected_students': rejected_students,

            'placement_percentage':
                round(placement_percentage, 2),

            'department_stats': department_stats,

            'company_stats': company_stats,

            'statuses':
                ApplicationStatus.objects.all(),

            'departments':
                Department.objects.all()
        }
    )

@login_required
@never_cache
def download_reports(request):

    if not request.user.is_staff:

        return redirect('student_dashboard')

    applications = Application.objects.select_related(
        'student__user',
        'student__department',
        'drive__company',
        'status'
    )

    # Filters

    status_filter = request.GET.get('status')

    department_filter = request.GET.get('department')

    company_filter = request.GET.get('company')

    # Status Filter

    if status_filter:

        applications = applications.filter(
            status__name=status_filter
        )

    # Department Filter

    if department_filter:

        applications = applications.filter(
            student__department__name=
            department_filter
        )

    # Company Filter

    if company_filter:

        applications = applications.filter(
            drive__company__name=
            company_filter
        )

    return render(
        request,
        'admin_panel/download_reports.html',
        {
            'applications': applications,

            'statuses':
                ApplicationStatus.objects.all(),

            'departments':
                Department.objects.all(),

            'companies':
                Company.objects.all()
        }
    )

@login_required
@never_cache
def students(request):

    if not request.user.is_staff:

        return redirect('student_dashboard')

    # Get search query

    query = request.GET.get('q')

    # Initial queryset

    students_list = StudentProfile.objects.all()

    # Search

    if query:

        students_list = students_list.filter(
            user__username__icontains=query
        )

    # Pagination

    paginator = Paginator(
        students_list,
        5
    )

    page_number = request.GET.get('page')

    students = paginator.get_page(
        page_number
    )

    return render(
        request,
        'admin_panel/students.html',
        {
            'students': students
        }
    )

@login_required
@never_cache
def export_csv(request):

    if not request.user.is_staff:

        return redirect('student_dashboard')

    applications = Application.objects.select_related(
        'student__user',
        'student__department',
        'drive__company',
        'status'
    )

    # Filters

    status_filter = request.GET.get('status')

    department_filter = request.GET.get('department')

    company_filter = request.GET.get('company')

    # Apply Filters

    if status_filter:

        applications = applications.filter(
            status__name=status_filter
        )

    if department_filter:

        applications = applications.filter(
            student__department__name=
            department_filter
        )

    if company_filter:

        applications = applications.filter(
            drive__company__name=
            company_filter
        )

    # CSV Response

    response = HttpResponse(
        content_type='text/csv'
    )

    response[
        'Content-Disposition'
    ] = (
        'attachment; '
        'filename="placement_report.csv"'
    )

    writer = csv.writer(response)

    # Header

    writer.writerow([
        'Student',
        'Email',
        'Department',
        'Company',
        'Role',
        'Status'
    ])

    # Data Rows

    for application in applications:

        writer.writerow([

            application.student.user.first_name,

            application.student.user.email,

            application.student.department.name,

            application.drive.company.name,

            application.drive.role,

            application.status.name

        ])

    return response