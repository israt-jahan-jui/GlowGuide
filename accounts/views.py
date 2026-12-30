from requests.exceptions import RequestException

from .services.weather import get_weather_for_profile
from .services.recommendations import generate_recommendations
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages

from .models import UserProfile
from .forms import RegistrationForm, ProfileForm


def register(request):

    if request.method == 'POST':
        form = RegistrationForm(request.POST)

        if form.is_valid():
            user = form.save()
            login(request, user)

            return redirect('profile')

    else:
        form = RegistrationForm()

    return render(request, 'accounts/register.html', {
        'form': form
    })


@login_required
def profile_setup(request):

    profile, created = UserProfile.objects.get_or_create(
        user=request.user,
        defaults={
            'skin_type': 'normal',
            'skin_concern': 'none',
            'hair_type': 'straight',
            'hair_concern': 'none',
            'scalp_type': 'normal',
            'hair_porosity': 'unknown',
            'monthly_budget': '500-1000',
        }
    )

    if request.method == 'POST':

        form = ProfileForm(
            request.POST,
            instance=profile
        )

        if form.is_valid():
            form.save()

            messages.success(
                request,
                'Your beauty profile has been saved successfully!'
            )

            return redirect('profile')

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'accounts/profile.html', {
        'form': form
    })


@login_required
def weather_recommendations(request):

    profile = UserProfile.objects.filter(
        user=request.user
    ).first()

    if not profile:
        messages.warning(
            request,
            "Please complete your beauty profile first."
        )
        return redirect('profile')

    try:
        weather = get_weather_for_profile(profile)

    except RequestException:
        weather = {
            "available": False,
            "message": "Weather service is temporarily unavailable."
        }

    recommendations = generate_recommendations(
        profile,
        weather
    )

    return render(
        request,
        'accounts/weather.html',
        {
            'profile': profile,
            'weather': weather,
            'recommendations': recommendations,
        }
    )
