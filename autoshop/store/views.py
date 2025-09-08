from django.db.models.functions import Random
from django.shortcuts import get_object_or_404, render, redirect
from django.http import HttpResponseNotFound, HttpResponse
import uuid
from store.forms import AddCarForm, UploadFileForm
from store.models import Car, Category, Tag


menu = [
    {'title': "AutoVibe", 'url_name': 'home'},
    {'title': 'Автомобили', 'url_name': 'cars'},
    {'title': "Добавить автомобиль", 'url_name': 'add_car'},
    {'title': "Загрузка файла", 'url_name': 'download'},
]


def handle_uploaded_file(f):
    name = f.name
    ext = ''
    if '.' in name:
        ext = name[name.rindex('.'):]
        name = name[:name.rindex('.')]
    suffix = str(uuid.uuid4())
    with open(f"uploads/{name}_{suffix}{ext}", "wb+") as destination:
        for chunk in f.chunks():
            destination.write(chunk)


def download(request):

    if request.method == "POST":
        form = UploadFileForm(request.POST, request.FILES)
        if form.is_valid():
            handle_uploaded_file(form.cleaned_data['file'])
    else:
        form = UploadFileForm()
    context = {
        'menu': menu,
        'title': 'Загрузка файла',
        'form': form
    }
    return render(request, 'store/test.html', context)


def add_car(request):
    if request.method == 'POST':
        form = AddCarForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = AddCarForm()
    context = {
        'title': 'Добавление автомобиля',
        'menu': menu,
        'form': form
    }
    return render(request, 'store/add_car.html', context)


def index(request):
    random_car = Car.objects.order_by(Random()).first()
    context = {
        'random_car': random_car,
        'menu': menu,
    }
    return render(request, 'store/index.html', context)


def car_detail(request, car_slug):
    car = get_object_or_404(Car, slug=car_slug)
    category = get_object_or_404(Category, slug=car.category.slug)
    context = {
        'title': car.name,
        'car': car,
        'cat_selected': category.pk,
        'menu': menu
    }
    return render(request, 'store/detail.html', context)


def cars(request):
    cars = Car.stock.all()
    context = {
        'cars': cars,
        'menu': menu,
        'title': 'Автомобили'
    }
    return render(request, 'store/cars.html', context)


def show_category(request, category_slug):
    category = get_object_or_404(Category, slug=category_slug)
    cars = Car.stock.filter(category_id=category.pk)
    data = {
        'title': f'Категория: {category.name}',
        'cars': cars,
        'cat_selected': category.pk,
        'menu': menu

    }

    return render(request, 'store/cars.html', context=data)


def show_tag_list(request, tag_slug):
    tag = get_object_or_404(Tag, slug=tag_slug)
    cars = tag.tags.filter(in_stock=Car.Status.IN_STOCK)
    data = {
        'title': f'Тег: {tag.name}',
        'cars': cars,
        'cat_selected': None,
        'menu': menu
    }
    return render(request, 'store/cars.html', context=data)


def page_not_found(request, exception):
    return HttpResponseNotFound('<h1>Страница не найдена :(</h1>')
