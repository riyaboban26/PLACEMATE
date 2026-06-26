from django.shortcuts import (
    render,
    redirect
)

from django.contrib.auth import (
    authenticate,
    login,
    logout
)


from .forms import RegisterForm

from students.models import StudentProfile
from django.views.decorators.cache import never_cache

def home(request):

    if request.user.is_authenticated:

        return redirect('student_dashboard')

    return render(request, 'home.html')

@never_cache
def register_view(request):

    if request.user.is_authenticated:
        return redirect('student_dashboard')

    form = RegisterForm()

    if request.method == 'POST':

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = form.save()

            user.set_password(
                form.cleaned_data['password']
            )

            user.save()

            StudentProfile.objects.create(

                user=user,

                department=form.cleaned_data['department'],

                cgpa=form.cleaned_data['cgpa'],

                phone=form.cleaned_data['phone'],

                skills=form.cleaned_data['skills']

            )

            login(request, user)

            return redirect('student_dashboard')

    return render(request,
                  'accounts/register.html',
                  {
                      'form': form
                  })

@never_cache
def login_view(request):

    # Already logged in

    if request.user.is_authenticated:

        if request.user.is_staff:

            return redirect('admin_dashboard')

        else:

            return redirect('student_dashboard')

    # Login form submitted

    if request.method == 'POST':

        username = request.POST['username']

        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            # Admin Login

            if user.is_staff:

                return redirect('admin_dashboard')

            # Student Login

            else:

                return redirect('student_dashboard')

    return render(
        request,
        'accounts/login.html'
    )


def logout_view(request):

    logout(request)

    return redirect('home')

@never_cache
def about(request):

    return render(
        request,
        'about.html'
    )


@never_cache
def contact(request):

    return render(
        request,
        'contact.html'
    )