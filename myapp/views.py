from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def Home(request):
    return render(request, 'home.html')
def aboutMe(request):
    return render(request, 'about.html')
def project(request):
    return render(request, 'project.html')
def Resume(request):
    return render(request, 'resume.html')
def contact(request):
    return render(request, 'contact.html')
