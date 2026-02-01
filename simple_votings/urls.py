"""
URL configuration for simple_votings project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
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

from main.views import *


urlpatterns = [
    path('admin/', admin.site.urls, name='admin'),
    path('', index, name='index'),
    path('create-voting-page', get_create_voting_page, name='get_create_voting_page'),
    path('register-page', get_register_page, name='get_register_page'),
    path('login-page', get_login_page, name='get_login_page'),
    path('register', register, name='register'),
    path('login', login, name='login'),
    path('logout', logout, name='logout'),
    path('create-voting', create_voting, name='create_voting'),
    path('delete-voting', delete_voting, name='delete_voting'),
    path('vote', vote, name='vote'),
    path('search', search, name='search'),
    path('complaint_page', get_complaint_page, name='get_complaint_page'),
    path('complaints_page', get_complaints_page, name='get_complaints_page'),
    path('complaint', complaint, name='complaint'),
    path('delete_user', delete_user_by_complaint, name='delete_user_by_complaint'),
    path('delete_voting', delete_voting_by_complaint, name='delete_voting_by_complaint'),
    path('delete_user_complaint', delete_user_complaint, name='delete_user_complaint'),
    path('delete_voting_complaint', delete_voting_complaint, name='delete_voting_complaint')
]
