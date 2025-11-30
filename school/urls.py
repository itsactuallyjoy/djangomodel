"""
URL configuration for schoolproject project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
 
from django.urls import path
from . import views

urlpatterns = [
    # Courses
    path('', views.course_list, name='course_list'),
    path('courses/detail/', views.course_detail, name='course_detail'),
    path('courses/create/', views.course_create, name='course_create'),

    # Trainers
    path('trainers/', views.trainer_list, name='trainer_list'),
    path('trainers/detail/', views.trainer_detail, name='trainer_detail'),
    path('trainers/create/', views.trainer_create, name='trainer_create'),

    # Announcements
    path('announcements/', views.announcement_list, name='announcement_list'),
    path('announcements/detail/', views.announcement_detail, name='announcement_detail'),
    path('announcements/create/', views.announcement_create, name='announcement_create'),
]
