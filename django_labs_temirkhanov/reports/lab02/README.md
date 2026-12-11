# Лабораторная работа № 2. Модели и CRUD

**Выполнил** — Темирханов Магомед Закриевич  
**Группа** — ПИЖ-б-о-25-1  
**Вариант** — 3, Комментарии

## Цель

Создать модель комментария, провести миграции и выполнить CRUD через Django ORM.

## Модель и запуск

В первой миграции создаётся таблица комментариев. Вторая добавляет `rating` и ограничение от 1 до 5. Валидаторы проверяют оценку при `full_clean()` и в форме. Ограничение в SQLite действует и при прямой записи через ORM.

Выполнить после установки зависимостей.

```bash
# Применяю готовые миграции, чтобы появились таблица комментариев и ограничение оценки.
python manage.py migrate
# Загружаю учебные записи, чтобы в списке уже были комментарии для проверки фильтров.
python manage.py loaddata demo
# Передаю код CRUD в оболочку Django. В ней уже подключены настройки проекта и ORM.
python manage.py shell < examples/comment_crud.py
python manage.py runserver
```

Открыть `http://127.0.0.1:8000/comments/`. Представление передаёт шаблону только `Comment.objects.filter(is_moderated=True)`. Почта на публичной странице не выводится.

[`comments/models.py`](../../comments/models.py)

```python
from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


# Один объект Comment соответствует одной строке в таблице комментариев.
class Comment(models.Model):
    user_name = models.CharField('Имя', max_length=100)
    email = models.EmailField('Электронная почта')
    text = models.TextField('Комментарий')
    # При создании Django сам ставит дату и время. Новые комментарии ждут модерации по умолчанию.
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    is_moderated = models.BooleanField('Прошёл модерацию', default=False)

    # По умолчанию оценка 3. Валидаторы модели проверяют диапазон от 1 до 5.
    rating = models.PositiveSmallIntegerField(
        'Оценка', default=3, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    class Meta:
        # CheckConstraint повторяет проверку в базе. Он сработает и при записи без full_clean.
        constraints = [
            models.CheckConstraint(
                condition=models.Q(rating__range=(1, 5)), name='comment_rating_1_to_5'
            )
        ]
        verbose_name = 'комментарий'
        verbose_name_plural = 'комментарии'
        # Сортирую от новых записей к старым. При одинаковом времени сравниваю их по id.
        ordering = ('-created_at', '-pk')

    # Для отображения объекта беру имя и первые 40 символов текста.
    def __str__(self):
        return f'{self.user_name}: {self.text[:40]}'
```

[`examples/comment_crud.py`](../../examples/comment_crud.py)

```python
from django.core.exceptions import ValidationError

from comments.models import Comment

# CREATE сразу сохраняет запись в базе. Django присваивает ей первичный ключ pk.
comment = Comment.objects.create(
    user_name='Мария', email='maria@example.com', text='Нужен список литературы.', rating=3
)
print('CREATE:', comment.pk, comment.user_name, comment.rating, comment.is_moderated)

# READ ищет одну запись по её ключу, а count ниже считает все комментарии.
found = Comment.objects.get(pk=comment.pk)
print('READ get:', found.text)
print('READ all, записей:', Comment.objects.count())

# На этапе UPDATE сначала меняю поля объекта в памяти.
found.rating = 5
found.is_moderated = True
# Перед записью запускаю валидацию явно. Вызов save сам по себе её не выполняет.
found.full_clean()
# В базе обновляю только оценку и флаг модерации. Затем перечитываю запись, чтобы проверить результат.
found.save(update_fields=['rating', 'is_moderated'])
found.refresh_from_db()
print('UPDATE:', found.rating, found.is_moderated)

# filter оставляет одобренные записи. exclude ниже выбирает остальные.
published = Comment.objects.filter(is_moderated=True)
print('FILTER:', list(published.values_list('user_name', 'rating')))
print('EXCLUDE:', list(Comment.objects.exclude(is_moderated=True).values_list('user_name', flat=True)))

# Ставлю заведомо неверную оценку, чтобы показать сообщение об ошибке валидации.
found.rating = 6
try:
    found.full_clean()
except ValidationError as error:
    print('ОШИБКА ВАЛИДАЦИИ:', error.message_dict['rating'][0])

# Сохраняю id перед удалением. После DELETE по этому id проверяю, что запись исчезла.
pk = found.pk
deleted, _ = found.delete()
print('DELETE, удалено:', deleted)
print('После удаления запись существует:', Comment.objects.filter(pk=pk).exists())
```

## Результат

![Миграции комментариев, включая оценку](screens/migrate.png)

Миграции комментариев, включая оценку


![CRUD, фильтрация, исключение и проверка рейтинга](screens/crud.png)

CRUD, фильтрация, исключение и проверка рейтинга


![Публичная страница с комментарием после модерации](screens/moderated.png)

Публичная страница с комментарием после модерации

## Контрольные вопросы

1. **Что такое модель?** Класс Python, который описывает структуру данных. В этой работе классу `Comment` соответствует таблица в SQLite.
2. **Какие бывают поля?** `CharField` хранит строку ограниченной длины, `TextField` — длинный текст, `DateTimeField` — дату и время, `BooleanField` — логическое значение, `EmailField` проверяет формат почты.
3. **Чем отличаются `blank` и `null`?** `blank=True` разрешает оставить поле пустым при валидации. `null=True` позволяет базе хранить SQL NULL.
4. **Для чего нужны миграции?** Они фиксируют изменения структуры базы. `makemigrations` создаёт файлы, `migrate` применяет их, `showmigrations` показывает состояние.
5. **Как создать суперпользователя?** Выполнить `python manage.py createsuperuser` и заполнить данные для входа в `/admin/`.
6. **Что такое ORM и как выполнить CRUD?** ORM работает с базой через Python-объекты. Для CRUD используются `create()`, `get()` или `filter()`, `save()` и `delete()`.
7. **Чем отличаются `filter()` и `get()`?** `filter()` возвращает QuerySet, в том числе пустой. `get()` ожидает одну запись и выбрасывает исключение при нуле или нескольких совпадениях.
8. **Как настроить загрузку изображений?** Установить Pillow, добавить `ImageField`, задать `MEDIA_ROOT` и `MEDIA_URL`. В режиме разработки подключить раздачу загруженных файлов в URLconf.
9. **Для чего нужен `__str__`?** Возвращает понятное текстовое представление объекта, которое показывает консоль и админка.
10. **Что будет, если выполнить только `makemigrations`?** Появится файл миграции. Схема базы обновится после `migrate`.

## Вывод

В shell комментарий создался, прочитался, обновился и удалился. Значение 6 вызвало ошибку валидации. На публичной странице показаны только одобренные записи.

[Документация Django по запросам](https://docs.djangoproject.com/en/5.2/topics/db/queries/)

[Ссылка на репозиторий](https://github.com/magatem1984-glitch/web-development)
