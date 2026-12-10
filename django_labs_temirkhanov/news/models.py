from django.db import models


class Category(models.Model):
    title = models.CharField('Название', max_length=100, unique=True)

    class Meta:
        verbose_name = 'категория'
        verbose_name_plural = 'категории'
        ordering = ('title',)

    def __str__(self):
        return self.title


class News(models.Model):
    title = models.CharField('Заголовок', max_length=150)
    content = models.TextField('Текст')
    category = models.ForeignKey(
        Category, on_delete=models.PROTECT, related_name='news', verbose_name='Категория'
    )
    photo = models.ImageField('Фото', upload_to='news/', blank=True)
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    updated_at = models.DateTimeField('Обновлено', auto_now=True)
    is_published = models.BooleanField('Опубликовано', default=True)

    class Meta:
        verbose_name = 'новость'
        verbose_name_plural = 'новости'
        ordering = ('-created_at', '-pk')

    def __str__(self):
        return self.title

    def category_name(self):
        return self.category.title
