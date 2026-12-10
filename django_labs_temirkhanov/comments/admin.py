from django.contrib import admin

from .models import Comment


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('user_name', 'rating', 'created_at', 'is_moderated')
    list_editable = ('is_moderated',)
    list_filter = ('is_moderated', 'rating')
    search_fields = ('user_name', 'email', 'text')
