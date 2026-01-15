from django.shortcuts import render, get_object_or_404
from .models import AutoSalon, Car


def home_page(request):
    autosalonlar = AutoSalon.objects.all()
    mashinalar = Car.objects.all()
    
    context = {
        'autosalons': autosalonlar,
        'cars': mashinalar
    }
    
    return render(request, 'index.html', context)


def autosalon_page(request, slug):
    autosalon = get_object_or_404(AutoSalon, slug=slug)
    cars = Car.objects.filter(autosalon_id=autosalon)
    
    context = {
        "autosalon": autosalon,
        "cars": cars
    }
    
    return render(request, 'autosalon.html', context)


def car_page(request, pk):
    car = get_object_or_404(Car, pk=pk)
    autosalons = AutoSalon.objects.all()

    return render(request, "car.html", {
        "car": car,
        "autosalons": autosalons
    })
