from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import *
import random
from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings

def LoginView(request):
    if request.method == "POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            user = authenticate(
                request,
                username = form.cleaned_data['username'],
                password = form.cleaned_data['password']
            )
            if user:
                login(request,user)
                return redirect('tasks:home')
            form.add_error(None, "Invalid credentials")
    else:
        form = LoginForm()

    return render(request, 'login.html') 

@login_required
def Logout_view(request):
    logout(request)
    messages.success(request, "Logged out successfully")
    return redirect('login')

def generate_otp():
    return str(random.randint(100000, 999999))

def SignUpView(request):
    if request.method == "POST":
        form = SignUpForm(request.POST)
        if form.is_valid():
            # otp = generate_otp()
            form.save()
            return redirect('login')
    else:
        form = SignUpForm()

    return render(request, 'Signup.html', {'form' : form})
