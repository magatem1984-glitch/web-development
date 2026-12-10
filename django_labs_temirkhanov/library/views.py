from django.shortcuts import render

from .models import Book


def index(request):
    books = Book.objects.select_related('author')
    return render(request, 'library/index.html', {'title': 'Библиотека', 'books': books})
