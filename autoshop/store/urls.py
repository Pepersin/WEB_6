from django.urls import path, register_converter
from . import views, converters
from django.shortcuts import redirect

register_converter(converters.CarConverter, 'car')


urlpatterns = [
    path('', views.index, name='home'),
    path('cars/', views.CarsView.as_view(), name='cars'),
    path('cars/<slug:car_slug>/', views.CarDetailView.as_view(), name='cars_detail'),
    path('category/<slug:category_slug>/', views.CategoryViem.as_view(), name='category'),
    path('tag/<slug:tag_slug>', views.TagViem.as_view(), name='tag'),
    path('add-car/', views.AddCar.as_view(), name='add_car'),
    path("update-car/<int:pk>/", views.CarUpdateView.as_view(), name="update_car"),
    path("delete-car/<int:pk>", views.CarDeleteView.as_view(), name="delete_car"),
    path('download/', views.download, name='download'),
]
