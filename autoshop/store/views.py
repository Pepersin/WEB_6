from django.db.models.functions import Random
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponseNotFound, HttpResponse

from store.models import Car

cats_dv = []


def index(request):
    random_car = Car.objects.order_by(Random()).first()
    return render(request, 'store/index.html', {'random_car': random_car})

def car_detail(request, car_slug):
    car = get_object_or_404(Car, slug=car_slug)
    context = {
        'title': car.name,
        'car': car
    }
    return render(request, 'store/detail.html', context)

def cars(request):
    cars = Car.stock.all()
    return render(request, 'store/cars.html', {'cars': cars})

def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена :(</h1>')

