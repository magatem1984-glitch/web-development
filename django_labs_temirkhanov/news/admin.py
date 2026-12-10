from django.contrib import admin

from .models import Category, News


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'created_at', 'updated_at', 'is_published')
    list_display_links = ('id', 'title')
    list_filter = ('is_published', 'category')
    list_editable = ('is_published',)
    search_fields = ('title', 'content')
    list_select_related = ('category',)


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('title',)
    search_fields = ('title',)
