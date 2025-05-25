from django.urls import path, register_converter
from . import views, converters
from django.shortcuts import redirect

register_converter(converters.CarConverter, 'car')


urlpatterns = [
    path('', views.index, name='home'),
    path('product/<int:product_id>/', views.product_detail, name='product_detail'),
    path('car/<str:car_name>/', views.car_detail, name='car_detail'),
    path('parts/category/<str:category_name>/', views.parts_category, name='parts_category'),
    path('parts/detail/<str:part_type>/', views.part_detail, name='part_detail'),
    path('all-parts/', views.all_parts, name='all_parts'),
    path('old-shop/', lambda request: redirect('home')),
    path('car-brands/', views.car_brands, name='car_brands'),
    path('cars/<str:category_name>/', views.car_category, name='car_category'),
]

