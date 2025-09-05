from django.contrib import admin
from django.urls import path, include

admin.site.site_header = "Панель администрирования"
admin.site.index_title = "AutoVibe"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('store.urls')),
]

handler404 = 'store.views.page_not_found'
