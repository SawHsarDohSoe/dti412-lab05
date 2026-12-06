
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import Group
from django.core.exceptions import PermissionDenied

from .forms import CustomUserCreationForm, InternshipRequestForm
from .models import InternshipRequest


# -------------------------
# User Registration
# -------------------------

def register(request):

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)

        if form.is_valid():
            user = form.save()

            student_group, created = Group.objects.get_or_create(
                name='Student'
            )

            user.groups.add(student_group)

            messages.success(request, 'Registration successful!')
            return redirect('login')

    else:
        form = CustomUserCreationForm()

    return render(
        request,
        'accounts/register.html',
        {'form': form}
    )


# -------------------------
# User Login
# -------------------------

def user_login(request):

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)

        if form.is_valid():
            user = form.get_user()
            login(request, user)

            messages.success(
                request,
                f'Welcome back, {user.username}!'
            )

            return redirect('dashboard')

        messages.error(request, 'Invalid username or password.')

    else:
        form = AuthenticationForm()

    return render(
        request,
        'accounts/login.html',
        {'form': form}
    )


# -------------------------
# User Logout
# -------------------------

def user_logout(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('login')


# -------------------------
# Dynamic Dashboard
# -------------------------

@login_required
def dashboard(request):

    user = request.user

    if user.is_superuser or user.groups.filter(name='Admin').exists():
        role = 'Admin'
        dashboard_content = 'User Controls'

    elif user.groups.filter(name='Lecturer').exists():
        role = 'Lecturer'
        dashboard_content = 'Review Queue'

    else:
        role = 'Student'
        dashboard_content = 'My Requests'

    return render(
        request,
        'accounts/dashboard.html',
        {
            'user': user,
            'role': role,
            'dashboard_content': dashboard_content,
        }
    )


# -------------------------
# Challenge A: Profile
# -------------------------

@login_required
def profile(request):

    user = request.user

    if user.is_superuser or user.groups.filter(name='Admin').exists():
        role = 'Admin'

    elif user.groups.filter(name='Lecturer').exists():
        role = 'Lecturer'

    else:
        role = 'Student'

    return render(
        request,
        'accounts/profile.html',
        {
            'user': user,
            'role': role,
        }
    )


# -------------------------
# Lecturer Dashboard
# -------------------------

@login_required
def lecturer_dashboard(request):

    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
        or request.user.groups.filter(name='Admin').exists()
    ):
        raise PermissionDenied

    return render(
        request,
        'accounts/lecturer_dashboard.html'
    )


# -------------------------
# Challenge D: Create Request
# -------------------------

@login_required
def create_request(request):

    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)

        if form.is_valid():
            internship = form.save(commit=False)
            internship.student = request.user
            internship.save()

            messages.success(
                request,
                'Internship request submitted!'
            )

            return redirect('my_requests')

    else:
        form = InternshipRequestForm()

    return render(
        request,
        'accounts/create_requests.html',
        {'form': form}
    )


# -------------------------
# Challenge D: My Requests
# -------------------------

@login_required
def my_requests(request):

    if not request.user.groups.filter(name='Student').exists():
        raise PermissionDenied

    requests = InternshipRequest.objects.filter(
        student=request.user
    )

    return render(
        request,
        'accounts/my_requests.html',
        {'requests': requests}
    )


# -------------------------
# Challenge D: Review Requests
# -------------------------

@login_required
def review_requests(request):

    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
        or request.user.groups.filter(name='Admin').exists()
    ):
        raise PermissionDenied

    requests = InternshipRequest.objects.all()

    return render(
        request,
        'accounts/review_requests.html',
        {'requests': requests}
    )


# -------------------------
# Challenge D: Approve / Reject
# -------------------------

@login_required
def update_request_status(request, request_id):

    if request.method != 'POST':
        raise PermissionDenied

    if not (
        request.user.groups.filter(name='Lecturer').exists()
        or request.user.is_superuser
        or request.user.groups.filter(name='Admin').exists()
    ):
        raise PermissionDenied

    internship = get_object_or_404(
        InternshipRequest,
        id=request_id
    )

    status = request.POST.get('status')

    if status in ['Approved', 'Rejected']:
        internship.status = status
        internship.save()

        messages.success(
            request,
            f'Request {status.lower()} successfully!'
        )

    return redirect('review_requests')
