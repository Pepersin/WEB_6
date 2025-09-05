from django.db.models.functions import Random
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponseNotFound, HttpResponse

from store.models import Car, Category, Tag

cats_dv = []


def index(request):
    random_car = Car.objects.order_by(Random()).first()
    return render(request, 'store/index.html', {'random_car': random_car})

def car_detail(request, car_slug):
    car = get_object_or_404(Car, slug=car_slug)
    category = get_object_or_404(Category, slug=car.category.slug)
    context = {
        'title': car.name,
        'car': car,
        'cat_selected': category.pk,
    }
    return render(request, 'store/detail.html', context)

def cars(request):
    cars = Car.stock.all()
    return render(request, 'store/cars.html', {'cars': cars})


def show_category(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    cars = Car.stock.filter(category_id=category.pk)
    data = {
        'title': f'Категория: {category.name}',
        'cars': cars,
        'cat_selected': category.pk,
    }

    return render(request, 'store/cars.html', context=data)

def show_tag_list(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    cars = tag.tags.filter(in_stock=Car.Status.IN_STOCK)
    data = {
        'title': f'Тег: {tag.name}',
        'cars': cars,
        'cat_selected': None,
    }
    return render(request, 'store/cars.html', context=data)


def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена :(</h1>')

