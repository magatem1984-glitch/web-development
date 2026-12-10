from django.db import models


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


class Book(models.Model):
    title = models.CharField('Название', max_length=150)
    year = models.PositiveSmallIntegerField('Год издания')
    isbn = models.CharField('ISBN', max_length=17, unique=True)
    # У книги один обязательный автор. CASCADE удаляет его книги.
    # related_name позволяет получить книги через author.books.
    author = models.ForeignKey(
        Author, on_delete=models.CASCADE, related_name='books', verbose_name='Автор'
    )

    class Meta:
        verbose_name = 'книга'
        verbose_name_plural = 'книги'
        ordering = ('title',)

    def __str__(self):
        return self.title
