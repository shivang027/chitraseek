from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from contact1.forms import ContactForm
import requests
from django.contrib.auth.forms import PasswordResetForm
def home_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('thank_you')  # create this view or URL
    else:
        form = ContactForm()
    return render(request, 'index.html', {'form': form})


def register_view(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = RegisterForm()
    return render(request, 'register.html', {'form': form})

def login_view(request):
    # Initialize forms
    password_reset_form = PasswordResetForm()
    
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    
    context = {
        'form': form,
        'password_reset_form': password_reset_form
    }
    
    return render(request, 'index.html', context)
    



def logout_view(request):
    logout(request)
    return redirect('login')

def loading(request):
    return render(request,"loading.html")

def result(request):
    return render(request,"result.html")


def search_face(request):
    if request.method == "POST":
        file = request.FILES['image']
        response = requests.post(
            "http://127.0.0.1:8001/recognize",
            files={"file": file}
        )
        data = response.json()
        return render(request, "result.html", {"data": data})
    return render(request, "upload.html")
