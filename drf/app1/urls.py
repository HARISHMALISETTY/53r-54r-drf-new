from django.contrib import admin
from django.urls import path
from .views import sample,Song,Users,getSongBySinger

urlpatterns = [
    path('sample/',sample.as_view()),
    path('song/',Song.as_view()),
    path('user/',Users.as_view()),
    path('songsBySinger/<str:singer>',getSongBySinger.as_view())
]