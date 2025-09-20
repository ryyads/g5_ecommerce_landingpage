from django.shortcuts import render
from .models import Movie  # make sure this is imported

def landing_page(request):
    movies = Movie.objects.filter(status='now_showing')
    return render(request, 'landing_page/index.html', {'movies': movies})

def coming_soon(request):
    movies = Movie.objects.filter(status='coming_soon')
    return render(request, 'landing_page/coming_soon.html', {'movies': movies})