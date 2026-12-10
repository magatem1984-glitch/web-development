from django.urls import path

from . import views

app_name = 'news'
urlpatterns = [
    path('', views.index, name='index'),
    path('hello/', views.hello, name='hello'),
    path('plain/', views.index, {'template': 'news/plain.html'}, name='plain'),
    path('test/', views.test_page, name='test'),
    path('<int:pk>/', views.detail, name='detail'),
]
