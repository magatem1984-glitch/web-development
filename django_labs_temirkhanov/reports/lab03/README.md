# Лабораторная работа № 3. Шаблоны и админка Django

**Выполнил** — Темирханов Магомед Закриевич  
**Группа** — ПИЖ-б-о-25-1  

## Цель

Передать данные из модели в HTML-шаблон и настроить управление новостями через Django Admin.

## Ход работы

Представление отбирает опубликованные записи и передаёт их в контекст под ключом `news`. В базовом шаблоне цикл `for` выводит заголовок, текст и дату. В админке столбцы настроены через `list_display`, ссылки на редактор — через `list_display_links`, поиск — через `search_fields`. Поле `photo` допускает пустое значение через `blank=True`.

После миграций и загрузки `demo` создать суперпользователя и запустить сервер.

```bash
# Создаю пользователя для входа в административную панель.
python manage.py createsuperuser
python manage.py runserver
```

Открыть `http://127.0.0.1:8000/news/plain/`. Для входа в админку использовать `http://127.0.0.1:8000/admin/`.

[`news/views.py`](../../news/views.py)

```python
from django.http import HttpResponse
from django.shortcuts import get_object_or_404, render

from .models import News


def hello(request):
    return HttpResponse('Hello world')


def test_page(request):
    return HttpResponse('Тестовая страница')


# Этот контроллер собирает данные ленты. Имя шаблона можно поменять для показа простой страницы.
def index(request, template='news/index.html'):
    # Беру только опубликованные новости и сразу загружаю их категории одним запросом с JOIN.
    news = News.objects.filter(is_published=True).select_related('category')
    # Передаю шаблону заголовок и список новостей. render собирает из них HTML-ответ.
    return render(request, template, {'title': 'Новости', 'news': news})


# pk приходит из адреса. По нему ищу конкретную опубликованную новость.
def detail(request, pk):
    # Если записи нет или она в черновиках, Django отдаст HTTP 404.
    item = get_object_or_404(
        News.objects.select_related('category'), pk=pk, is_published=True
    )
    return render(request, 'news/detail.html', {'title': item.title, 'item': item})
```

[`templates/news/plain.html`](../../templates/news/plain.html)

```html
<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  <title>{{ title }}</title>
</head>
<body>
  {# Вывожу заголовок, который контроллер передал в контексте. #}
  <h1>{{ title }}</h1>
  {# Для каждой новости создаю отдельный article. #}
  {% for item in news %}
    <article>
      <h2>{{ item.title }}</h2>
      {# Показываю текст с переносами строк. Ниже форматирую дату в привычном виде. #}
      <p>{{ item.content|linebreaksbr }}</p>
      <p>{{ item.created_at|date:"d.m.Y H:i" }}</p>
    </article>
  {# Если запрос не вернул новостей, показываю одну понятную подпись вместо списка. #}
  {% empty %}
    <p>Пока нет опубликованных новостей.</p>
  {% endfor %}
</body>
</html>
```

[`news/admin.py`](../../news/admin.py)

```python
from django.contrib import admin

from .models import Category, News


# Связываю настройки NewsAdmin с моделью News.
@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'created_at', 'updated_at', 'is_published')
    list_display_links = ('id', 'title')
    # Добавляю фильтры по категории и статусу. Статус можно менять прямо в таблице через list_editable.
    list_filter = ('is_published', 'category')
    list_editable = ('is_published',)
    # Поисковая строка админки ищет по заголовку и содержимому.
    search_fields = ('title', 'content')
    # Данные категорий загружаются вместе с новостями. Иначе при выводе каждой строки был бы отдельный запрос.
    list_select_related = ('category',)


# Для категорий регистрирую отдельный раздел админки со списком и поиском по названию.
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)
```

## Результат

![Базовый шаблон с данными из SQLite](screens/plain.png)

Базовый шаблон с данными из SQLite


![Настроенный список новостей в админке](screens/admin-list.png)

Настроенный список новостей в админке


![Поиск новости по заголовку](screens/admin-search.png)

Поиск новости по заголовку


![Подтверждение добавления новости с пустым полем «Фото»](screens/admin-add.png)

Подтверждение добавления новости с пустым полем «Фото»

## Вывод

На странице показаны опубликованные новости. Поиск в админке находит запись по заголовку, а сохранение формы работает с пустым полем фотографии.

[Документация Django Admin](https://docs.djangoproject.com/en/5.2/ref/contrib/admin/)

[Ссылка на репозиторий](https://github.com/magatem1984-glitch/web-development)
