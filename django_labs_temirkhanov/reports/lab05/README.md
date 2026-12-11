# Лабораторная работа № 5. Внешний вид шаблона, теги и фильтры

**Выполнил** — Темирханов Магомед Закриевич  
**Группа** — ПИЖ-б-о-25-1  

## Цель

Оформить ленту новостей с Bootstrap и вывести данные с помощью переменных, тегов и фильтров Django.

## Ход работы

Базовый шаблон подключает Bootstrap 5 через CDN и задаёт навигацию. Шаблон ленты наследует его через `extends`. Карточки выстраиваются в одну колонку на узком экране.

| Конструкция | Что делает |
| --- | --- |
| `{{ title }}`, `{{ item.category_name }}` | Выводят заголовок и результат метода модели |
| `for`, `empty`, `forloop.counter` | Выводят и нумеруют новости или показывают пустое состояние |
| `if item.photo` | Показывает загруженное изображение или подпись «Без фотографии» |
| `cycle` | Чередует классы цвета заголовка |
| `now`, `date` | Показывают текущее время страницы и форматируют дату публикации |
| `truncatewords`, `linebreaksbr` | Сокращают текст карточки и сохраняют переносы |
| `url` | Формирует адрес полной новости по имени маршрута |

Открыть `http://127.0.0.1:8000/news/` после миграций, загрузки `demo` и запуска `python manage.py runserver`. Чтобы повторить проверку изображения, в админке открыть новость «Практикум по Django» и загрузить [объявление](../../examples/django-workshop.png) в поле «Фото».

[`templates/base.html`](../../templates/base.html)

```html
{% load static %}
<!doctype html>
<html lang="ru">
<head>
  <meta charset="utf-8">
  {# Задаю ширину страницы по ширине экрана. Это нужно для адаптивной вёрстки. #}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{{ title }} · Студенческий журнал</title>
  {# Сначала подключаю Bootstrap из CDN, затем свои стили поверх него. #}
  <link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.8/dist/css/bootstrap.min.css">
  {# Тег static формирует путь к CSS проекта. Для этого в начале загружена библиотека static. #}
  <link rel="stylesheet" href="{% static 'news/site.css' %}">
</head>
<body>
  <header class="site-header">
    {# Ссылки строю по именам маршрутов. При смене пути адреса в меню обновятся автоматически. #}
    <nav class="container site-nav" aria-label="Основная навигация">
      <a class="brand" href="{% url 'news:index' %}">Студенческий журнал</a>
      {# Из request беру имя текущего приложения. Его пункт меню помечаю через aria-current. #}
      <div class="nav-links">
        <a href="{% url 'news:index' %}"{% if request.resolver_match.app_name == 'news' %} aria-current="page"{% endif %}>Новости</a>
        <a href="{% url 'comments:index' %}"{% if request.resolver_match.app_name == 'comments' %} aria-current="page"{% endif %}>Комментарии</a>
        <a href="{% url 'library:index' %}"{% if request.resolver_match.app_name == 'library' %} aria-current="page"{% endif %}>Библиотека</a>
        <a href="{% url 'admin:index' %}">Админка</a>
      </div>
    </nav>
  </header>
  {# Здесь базовый шаблон оставляет место, куда дочерняя страница подставит свой блок content. #}
  <main class="container site-main">{% block content %}{% endblock %}</main>
</body>
</html>
```

[`templates/news/index.html`](../../templates/news/index.html)

```html
{% extends 'base.html' %}
{# Лента наследует каркас из base.html и заполняет только центральную часть страницы. #}
{% block content %}
  <h1 class="page-title">{{ title }}</h1>
  {# now показывает время, когда сервер собрал эту страницу. Дата каждой новости берётся из модели. #}
  <p class="page-time">Время просмотра {% now "d.m.Y H:i" %}</p>
  <div class="news-list">
    {# На каждый объект из контекста создаю карточку. Если список пуст, сработает empty. #}
    {% for item in news %}
      <article class="card news-card">
        <div class="news-body">
          {# Вывожу категорию и форматирую время публикации фильтром date. #}
          <div class="news-meta">{{ item.category_name }} · {{ item.created_at|date:"d.m.Y H:i" }}</div>
          {# cycle чередует цвета заголовков, а forloop.counter нумерует карточки с единицы. #}
          <h2 class="{% cycle 'text-danger' 'text-success' %}">{{ forloop.counter }}. {{ item.title }}</h2>
          {# На карточке оставляю первые 35 слов и преобразую переносы строк в HTML. #}
          <p>{{ item.content|truncatewords:35|linebreaksbr }}</p>
          {# Передаю номер новости в именованный маршрут. Получается ссылка именно на эту запись. #}
          <a href="{% url 'news:detail' item.pk %}">Читать новость</a>
        </div>
        <div class="news-photo">
          {# Перед обращением к photo.url проверяю, что картинка загружена. Иначе показываю подпись. #}
          {% if item.photo %}
            <img src="{{ item.photo.url }}" alt="Иллюстрация к новости «{{ item.title }}»">
          {% else %}
            <span>Без фотографии</span>
          {% endif %}
        </div>
      </article>
    {% empty %}
      <p>Пока нет опубликованных новостей.</p>
    {% endfor %}
  </div>
{% endblock %}
```

## Результат

![Лента с фото у первой новости и пустым полем у второй](screens/feed.png)

Лента с фото у первой новости и пустым полем у второй


![Полный текст новости по ссылке «Читать новость»](screens/detail.png)

Полный текст новости по ссылке «Читать новость»

## Вывод

В ленте выводятся категория, дата и краткий текст. Ссылка открывает полную новость. Проверил загрузку изображения и ширину страницы на экране 390 пикселей.

- [Теги и фильтры Django](https://docs.djangoproject.com/en/5.2/ref/templates/builtins/)
- [Bootstrap 5](https://getbootstrap.com/docs/5.3/getting-started/introduction/)
- [Ссылка на репозиторий](https://github.com/magatem1984-glitch/web-development)
