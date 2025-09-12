from django.urls import path, register_converter
from . import views, converters
from django.shortcuts import redirect

register_converter(converters.CarConverter, 'car')


urlpatterns = [
    path('', views.index, name='home'),
    path('cars/', views.CarsView.as_view(), name='cars'),
    path('cars/<slug:car_slug>/', views.CarDetailView.as_view(), name='cars_detail'),
    path('category/<slug:category_slug>/',
         views.CategoryViem.as_view(), name='category'),
    path('tag/<slug:tag_slug>', views.TagViem.as_view(), name='tag'),
    path('add-car/', views.AddCar.as_view(), name='add_car'),
    path("update-car/<int:pk>/", views.CarUpdateView.as_view(), name="update_car"),
    path("delete-car/<int:pk>", views.CarDeleteView.as_view(), name="delete_car"),
    path('download/', views.download, name='download'),
    path("feedback/", views.FeedbackView.as_view(), name="feedback"),
    path('delete-feedback/<int:feedback_id>/',
         views.DeleteFeedback.as_view(), name='delete_feedback'),
    path('edit-feedback/<int:feedback_id>/',
         views.EditFeedback.as_view(), name='edit_feedback'),
    path('delete-comment/<int:comment_id>/',
         views.DeleteComment.as_view(), name='delete_comment'),
    path('edit-comment/<int:comment_id>/',
         views.EditComment.as_view(), name='edit_comment'),
    path('car/<slug:car_slug>/add-comment/',
         views.AddComment.as_view(), name='add_comment'),
    path('like-car/<slug:car_slug>/', views.like_car, name='like_car'),
]
