from django.shortcuts import render

from .models import Comment


def index(request):
    comments = Comment.objects.filter(is_moderated=True)
    return render(request, 'comments/index.html', {'title': 'Комментарии', 'comments': comments})
