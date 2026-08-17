from django.urls import path
from . import views

urlpatterns = [
    path('', views.cover,name='cover'),
    path('home/', views.Home, name='home'),
    path('about/', views.aboutMe, name='about'),
    path('project/', views.project, name='project'),
    path('resume/', views.Resume, name='resume'),
    path('contact/', views.contact, name='contact'),
]

