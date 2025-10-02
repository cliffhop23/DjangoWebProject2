"""
Definition of views.
"""

from datetime import datetime
from django.shortcuts import render, redirect
from django.http import HttpRequest
from django.contrib.auth import login, logout, authenticate
from app.forms import BootstrapAuthenticationForm

def home(request):
    """Renders the home page."""
    assert isinstance(request, HttpRequest)
    context = {
            'title':'Home Page',
            'year':datetime.now().year,
        }
    if request.user.is_authenticated:
        context['message'] = f'Hello, {request.user.username}!'
    return render(
        request,
        'app/index.html',
        context
    )

def login_view(request):
    """Renders the login page and handles login logic."""
    if request.method == 'POST':
        form = BootstrapAuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                request.session['user_ip'] = request.META.get('REMOTE_ADDR')
                request.session['user_agent'] = request.META.get('HTTP_USER_AGENT')
                return redirect('home')
    else:
        form = BootstrapAuthenticationForm()
    return render(request, 'app/login.html', {'form': form, 'title': 'Log in', 'year':datetime.now().year,})

def logout_view(request):
    """Logs the user out."""
    logout(request)
    return redirect('home')

def contact(request):
    """Renders the contact page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/contact.html',
        {
            'title':'Contact',
            'message':'Your contact page.',
            'year':datetime.now().year,
        }
    )

def about(request):
    """Renders the about page."""
    assert isinstance(request, HttpRequest)
    return render(
        request,
        'app/about.html',
        {
            'title':'About',
            'message':'Your application description page.',
            'year':datetime.now().year,
        }
    )
