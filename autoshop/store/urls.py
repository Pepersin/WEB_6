from django.urls import path, register_converter
from . import views, converters
from django.shortcuts import redirect

register_converter(converters.CarConverter, 'car')


urlpatterns = [
    path('', views.index, name='home'),
    path('cars/', views.cars, name='cars'),
    path('cars/<slug:car_slug>/', views.car_detail, name='cars_detail'),
    path('category/<slug:category_slug>/', views.show_category, name='category'),
    path('tag/<slug:tag_slug>', views.show_tag_list, name='tag'),
    path('add-car/', views.add_car, name='add_car'),
    path('download/', views.download, name='download')
]

