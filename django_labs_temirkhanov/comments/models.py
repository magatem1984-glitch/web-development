from django.core.validators import MaxValueValidator, MinValueValidator
from django.db import models


class Comment(models.Model):
    user_name = models.CharField('Имя', max_length=100)
    email = models.EmailField('Электронная почта')
    text = models.TextField('Комментарий')
    created_at = models.DateTimeField('Создано', auto_now_add=True)
    is_moderated = models.BooleanField('Прошёл модерацию', default=False)

    rating = models.PositiveSmallIntegerField(
        'Оценка', default=3, validators=[MinValueValidator(1), MaxValueValidator(5)]
    )

    class Meta:
        constraints = [
            models.CheckConstraint(
                condition=models.Q(rating__range=(1, 5)), name='comment_rating_1_to_5'
            )
        ]
        verbose_name = 'комментарий'
        verbose_name_plural = 'комментарии'
        ordering = ('-created_at', '-pk')

    def __str__(self):
        return f'{self.user_name}: {self.text[:40]}'
