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
    path('delete_voting_complaint', delete_voting_complaint, name='delete_voting_complaint'),
    path('add_comment', add_comment, name='add_comment'),
    path('get_comments_json', get_comments_json, name='get_comments_json'),
    path('user_profile', get_user_profile_page, name='get_user_profile_page'),
]
