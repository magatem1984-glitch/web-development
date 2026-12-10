from django.core.exceptions import ValidationError

from comments.models import Comment

comment = Comment.objects.create(
    user_name='Мария', email='maria@example.com', text='Нужен список литературы.', rating=3
)
print('CREATE:', comment.pk, comment.user_name, comment.rating, comment.is_moderated)

found = Comment.objects.get(pk=comment.pk)
print('READ get:', found.text)
print('READ all, записей:', Comment.objects.count())

found.rating = 5
found.is_moderated = True
found.full_clean()
found.save(update_fields=['rating', 'is_moderated'])
found.refresh_from_db()
print('UPDATE:', found.rating, found.is_moderated)

published = Comment.objects.filter(is_moderated=True)
print('FILTER:', list(published.values_list('user_name', 'rating')))
print('EXCLUDE:', list(Comment.objects.exclude(is_moderated=True).values_list('user_name', flat=True)))

found.rating = 6
try:
    found.full_clean()
except ValidationError as error:
    print('ОШИБКА ВАЛИДАЦИИ:', error.message_dict['rating'][0])

pk = found.pk
deleted, _ = found.delete()
print('DELETE, удалено:', deleted)
print('После удаления запись существует:', Comment.objects.filter(pk=pk).exists())
