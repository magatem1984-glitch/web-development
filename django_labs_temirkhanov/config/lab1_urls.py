from django.contrib import admin
from django.urls import include, path

from news import views

news_patterns = [
    path('', views.hello, name='index'),
    path('test/', views.test_page, name='test'),
]

urlpatterns = [
    path('news/', include((news_patterns, 'news'))),
    path('admin/', admin.site.urls),
]
