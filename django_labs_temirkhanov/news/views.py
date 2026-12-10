from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import News


def hello(request):
    return HttpResponse('Hello world')


def test_page(request):
    return HttpResponse('Тестовая страница')


def index(request, template='news/index.html'):
    news = News.objects.filter(is_published=True).select_related('category')
    return render(request, template, {'title': 'Новости', 'news': news})


def detail(request, pk):
    item = get_object_or_404(
        News.objects.select_related('category'), pk=pk, is_published=True
    )
    return render(request, 'news/detail.html', {'title': item.title, 'item': item})
