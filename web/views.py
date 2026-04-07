from django.contrib import messages
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render

from .models import ContactMessage
from .services.football_data import get_dashboard_data


def index(request):
    return render(request, 'web/index.html')


def about(request):
    return render(request, 'web/about.html')


def trophies(request):
    return render(request, 'web/trophies.html')


def players(request):
    return render(request, 'web/players.html')


def gallery(request):
    return render(request, 'web/gallery.html')


@login_required(login_url='login')
def dashboard(request):
    return render(request, 'web/dashboard.html', get_dashboard_data())


def register_page(request):
    if request.method == 'POST':
        full_name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')
        confirm_password = request.POST.get('confirmPassword', '')

        if not all([full_name, email, password, confirm_password]):
            messages.error(request, 'Please complete all registration fields.')
            return render(request, 'web/register.html')

        if password != confirm_password:
            messages.error(request, 'Passwords do not match.')
            return render(request, 'web/register.html')

        if User.objects.filter(username=email).exists():
            messages.error(request, 'An account with this email already exists.')
            return render(request, 'web/register.html')

        first_name, _, last_name = full_name.partition(' ')
        user = User.objects.create_user(
            username=email,
            email=email,
            password=password,
            first_name=first_name,
            last_name=last_name,
        )
        login(request, user)
        messages.success(request, 'Registration successful. You are now logged in.')
        return redirect('index')

    return render(request, 'web/register.html')


def login_page(request):
    if request.method == 'POST':
        email = request.POST.get('email', '').strip().lower()
        password = request.POST.get('password', '')

        if not email or not password:
            messages.error(request, 'Email and password are required.')
            return render(request, 'web/login.html')

        user = authenticate(request, username=email, password=password)
        if user is None:
            messages.error(request, 'Invalid email or password.')
            return render(request, 'web/login.html')

        login(request, user)
        messages.success(request, 'Login successful.')
        return redirect('index')

    return render(request, 'web/login.html')


def logout_page(request):
    logout(request)
    messages.info(request, 'You have been logged out.')
    return redirect('index')


def contact_page(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_body = request.POST.get('message', '').strip()
        agreed_policy = request.POST.get('privacyPolicy') == 'on'

        if not all([name, email, subject, message_body]) or not agreed_policy:
            messages.error(request, 'Please fill all fields and accept the privacy policy.')
            return render(request, 'web/contact.html')

        ContactMessage.objects.create(
            name=name,
            email=email,
            subject=subject,
            message=message_body,
        )
        messages.success(request, 'Thank you! Your message has been sent successfully.')
        return redirect('contact')

    return render(request, 'web/contact.html')
