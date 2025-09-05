from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm
from contact1.forms import ContactForm
import requests
from django.contrib.auth.forms import PasswordResetForm
from data2.views import search_student_by_image
from data2.forms import ImageUploadForm
from data2.models import Student
import base64
# def home_view(request):
#     if request.method == 'POST':
#         form = ContactForm(request.POST)
#         if form.is_valid():
#             form.save()
#             return redirect('thank_you')  # create this view or URL
#     else:
#         form = ContactForm()
#     return render(request, 'index.html', {'form': form})




def home_view(request):
    form = ContactForm()
    image_form = ImageUploadForm()
    result = None
    confidence = None
    success_message = ""
    uploaded_image_url = None  # base64 image

    if request.method == "POST":
        if "contact_submit" in request.POST:
            form = ContactForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('thank_you')

        elif "image_submit" in request.POST:
            image_form = ImageUploadForm(request.POST, request.FILES)
            if image_form.is_valid():
                uploaded_file = image_form.cleaned_data["image"]

                # ✅ Convert uploaded image to base64
                uploaded_image_url = "data:image/jpeg;base64," + base64.b64encode(uploaded_file.read()).decode()

                # Reset pointer so face_recognition can read again
                uploaded_file.seek(0)

                # Perform face recognition
                result, confidence = search_student_by_image(uploaded_file)
            print(confidence)
    # Get all students (optional if you want to display)
    students = Student.objects.all()

    return render(request, "index.html", {
        "form": form,
        "image_form": image_form,
        "result": result,
        "confidence": confidence,
        "uploaded_image_url": uploaded_image_url,
        "success_message": success_message,
        "students": students,
    })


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






