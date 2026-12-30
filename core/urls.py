
from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path(
        'beauty-guide/',
        views.beauty_guide,
        name='beauty_guide'
    ),
]
