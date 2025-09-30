from django.http import HttpResponse
from django.shortcuts import render

def home(request):
    # return render(request, 'home.html')
    return HttpResponse("Hello, World!")

def profile(request):
    return HttpResponse("This is the profile page.")

def dashboard(request):
    return HttpResponse("Welcome to the dashboard.")

def about(request):
    return render(request, 'about.html')