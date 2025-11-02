# urls.py
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('file-mode/', views.file_mode, name='file_mode'),
    path('text-mode/', views.text_mode, name='text_mode'),
    path('history/', views.history, name='history'),
    path('history_field/<int:operation_id>', views.history_field, name='history_field'),
    path('result/', views.result, name='result'),
    path('download/<str:filename>/', views.download_file, name='download_file'),
]