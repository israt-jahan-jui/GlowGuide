
from django.shortcuts import render


def home(request):
    return render(request, 'core/home.html')


def beauty_guide(request):
    return render(request, 'core/beauty_guide.html')
