# Лабораторная работа № 4. Связи моделей

**Выполнил** — Темирханов Магомед Закриевич  
**Группа** — ПИЖ-б-о-25-1  
**Вариант** — 3, Библиотека

## Цель

Связать авторов и книги, проверить внешний ключ в SQLite и настроить работу со связанными записями в админке.

## Теория

`ForeignKey` задаёт отношение «многие к одному». `ManyToManyField` связывает несколько объектов с несколькими другими через промежуточную таблицу. `OneToOneField` задаёт соответствие один к одному.

В библиотеке у книги ровно один автор, а у автора может быть несколько книг. Для книги `author` обязателен, поэтому используются значения `null=False` и `blank=False` по умолчанию. Значение `default` не задано, чтобы автора выбирали явно. `related_name='books'` даёт обратный доступ `author.books.all()`. При удалении автора Django удаляет и его книги благодаря `on_delete=models.CASCADE`.

SQLite хранит ограничение `author_id → library_author.id`. Каскад здесь выполняет ORM Django. В `PRAGMA foreign_key_list` SQLite показывает `NO ACTION` для собственного действия базы.

[`library/models.py`](../../library/models.py)

```python
from django.db import models


# У автора храню имя, фамилию и биографию. Фотографию можно оставить пустой.
class Author(models.Model):
    first_name = models.CharField('Имя', max_length=80)
    last_name = models.CharField('Фамилия', max_length=80)
    biography = models.TextField('Биография')
    photo = models.ImageField('Фото', upload_to='authors/', blank=True)

    class Meta:
        verbose_name = 'автор'
        verbose_name_plural = 'авторы'
        ordering = ('last_name', 'first_name')

    def __str__(self):
        return f'{self.first_name} {self.last_name}'


# Книги хранятся отдельно. В каждой записи указываю название, год, ISBN и автора.
class Book(models.Model):
    title = models.CharField('Название', max_length=150)
    year = models.PositiveSmallIntegerField('Год издания')
    # ISBN храню как строку, потому что в нём могут быть дефисы. unique не даёт повторить номер.
    isbn = models.CharField('ISBN', max_length=17, unique=True)
    # У книги один обязательный автор. CASCADE удаляет его книги.
    # related_name позволяет получить книги через author.books.
    # У одной книги один автор, а один автор может быть у нескольких книг. В базе у книги будет поле author_id.
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, related_name='books', verbose_name='Автор'
    )

    class Meta:
        verbose_name = 'книга'
        verbose_name_plural = 'книги'
        ordering = ('title',)

    def __str__(self):
        # Текстовое имя книги в админке — её название. Для автора аналогично показываю полное имя.
        return self.title
```

[`library/admin.py`](../../library/admin.py)

```python
from django.contrib import admin

from .models import Author, Book


# Добавляю авторов в админку. Поиск по имени, фамилии и биографии задаю через search_fields.
@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name')
    list_display_links = ('last_name', 'first_name')
    search_fields = ('first_name', 'last_name', 'biography')


# Регистрирую книги отдельно, чтобы показать таблицу и работу связи с автором.
@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'isbn')
    # Через фильтры оставляю книги конкретного автора или года. Год можно менять прямо в списке.
    list_filter = ('author', 'year')
    list_editable = ('year',)
    # Двойное подчёркивание даёт поиск по полям связанного автора, даже в разделе книг.
    search_fields = ('title', 'isbn', 'author__first_name', 'author__last_name')
    # Подгружаю автора вместе с книгой, чтобы не делать новый запрос для каждой строки.
    list_select_related = ('author',)
```

## Проверка

Файл миграции уже находится в проекте. Обычный запуск применяет его через `migrate`.

```bash
# Проверяю, совпадают ли модели с готовыми миграциями. Эта проверка новых файлов не создаёт.
python manage.py makemigrations --check --dry-run
# Применяю миграции и создаю таблицы со связью между автором и книгой.
python manage.py migrate
# Проверяю, что миграция приложения library применена.
python manage.py showmigrations library
# Смотрю SQL первой миграции, в том числе столбец author_id и ссылку на таблицу авторов.
python manage.py sqlmigrate library 0001
python manage.py runserver
```

В админке добавил временного автора и две его книги. В списке книг применил фильтр по этому автору и изменил год одной книги прямо в таблице. При удалении автора Django показал обе зависимые книги. После подтверждения запрос к SQLite вернул 0 книг этого автора. Три начальные книги остались.

![Создание и применение миграции библиотеки](screens/migrate.png)

Создание и применение миграции библиотеки


![DDL и фактические столбцы и внешний ключ SQLite](screens/schema.png)

DDL и фактические столбцы и внешний ключ SQLite


![Список книг с именами авторов](screens/admin-books.png)

Список книг с именами авторов


![Форма добавления книги с выбранным автором](screens/admin-add-book.png)

Форма добавления книги с выбранным автором


![Фильтр по автору и две связанные книги](screens/admin-filter.png)

Фильтр по автору и две связанные книги


![Подтверждение каскадного удаления автора и его книг](screens/admin-cascade.png)

Подтверждение каскадного удаления автора и его книг

## Вывод

Внешний ключ связал книги с авторами. В админке работают поиск, фильтр и изменение года. Удаление временного автора удалило только две его книги.

[Документация Django по связи многие к одному](https://docs.djangoproject.com/en/5.2/topics/db/examples/many_to_one/)

[Ссылка на репозиторий](https://github.com/magatem1984-glitch/web-development)
