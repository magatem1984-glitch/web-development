# Лабораторная работа № 1. Виртуальное окружение, контроллеры и маршруты

**Выполнил** — Темирханов Магомед Закриевич  
**Группа** — ПИЖ-б-о-25-1  

## Цель

Создать виртуальное окружение Python, установить Django и подключить два контроллера через маршрутизатор.

## Ход работы

Виртуальное окружение хранит библиотеки проекта отдельно. В режиме первой работы корневой URLconf передаёт маршруты с префиксом `news/` в `include()`. Пустой остаток адреса выбирает `hello()`, а остаток `test/` — `test_page()`.

Выполнить из папки с `manage.py` в WSL.

```bash
# Создаю отдельное окружение, чтобы у проекта были свои зависимости.
python3 -m venv .venv
# Активирую окружение. Теперь python и pip берутся из .venv.
source .venv/bin/activate
# Устанавливаю версии библиотек из requirements.txt через Python этого окружения.
python -m pip install -r requirements.txt
# Применяю миграции. Например, Django создаёт таблицы для пользователей и админки.
python manage.py migrate
# Запускаю сервер с отдельными настройками первой лабы. В них выбран свой файл маршрутов.
python manage.py runserver --settings=config.lab1_settings
```

Открыть `http://127.0.0.1:8000/news/` и `http://127.0.0.1:8000/news/test/`. Админка доступна по `/admin/`.

[`config/lab1_urls.py`](../../config/lab1_urls.py)

```python
from django.contrib import admin
from django.urls import include, path

# Импортирую функции, которые Django вызовет после совпадения маршрута.
from news import views

# Маршруты здесь задаю относительно /news/. Django уже отделит эту часть адреса.
news_patterns = [
    # Пустой остаток совпадёт с /news/ и вызовет hello.
    path('', views.hello, name='index'),
    # Если после /news/ осталось test/, вызовется test_page.
    path('test/', views.test_page, name='test'),
]

urlpatterns = [
    # include передаёт остаток адреса списку news_patterns.
    path('news/', include((news_patterns, 'news'))),
    # По /admin/ подключаю готовый набор маршрутов админки Django.
    path('admin/', admin.site.urls),
]
```

```python
# Функция получает HTTP-запрос и сразу возвращает ответ с текстом Hello world.
def hello(request):
    return HttpResponse('Hello world')


# Этот контроллер отвечает другим текстом. Так на защите видно, что маршрут выбрал другую функцию.
def test_page(request):
    return HttpResponse('Тестовая страница')
```

Код контроллеров находится в [`news/views.py`](../../news/views.py).

## Результат

![Проверка виртуального окружения и журнал сервера](screens/run.png)

Проверка виртуального окружения и журнал сервера


![Ответ маршрута /news/](screens/hello.png)

Ответ маршрута /news/


![Ответ вложенного маршрута /news/test/](screens/test.png)

Ответ вложенного маршрута /news/test/

## Вывод

Оба URL возвращают свой текст. Префикс `news/` задаётся один раз, а вложенные маршруты определяются отдельно.

[Документация Django по маршрутизации](https://docs.djangoproject.com/en/5.2/topics/http/urls/)

[Ссылка на репозиторий](https://github.com/magatem1984-glitch/web-development)
