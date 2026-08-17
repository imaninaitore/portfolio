from django.shortcuts import render
from django.http import HttpResponse


# Create your views here.
def cover(request):
    return HttpResponse("PORTFOLIO:ALICE WANGARI, professional title:Architect : image ")
def Home(request):
    return HttpResponse("contains: A brief introduction, a strong hook, and featured highlights of your best work.")
def aboutMe(request):
    return HttpResponse("contains:A short bio, your core philosophy, background, and personal touch.")
def project(request):
    return HttpResponse("contains:individual works, challenges, processes, and results.")
def Resume(request):
    return HttpResponse("contains:breakdown of work history, education, skills, and awards.")
def contact(request):
    return HttpResponse("contains:Direct email, phone number, location, and links to professional profiles like LinkedIn")
