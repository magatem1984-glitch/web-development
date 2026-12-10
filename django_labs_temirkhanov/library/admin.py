from django.contrib import admin

from .models import Author, Book


@admin.register(Author)
class AuthorAdmin(admin.ModelAdmin):
    list_display = ('last_name', 'first_name')
    list_display_links = ('last_name', 'first_name')
    search_fields = ('first_name', 'last_name', 'biography')


@admin.register(Book)
class BookAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'year', 'isbn')
    list_filter = ('author', 'year')
    list_editable = ('year',)
    search_fields = ('title', 'isbn', 'author__first_name', 'author__last_name')
    list_select_related = ('author',)
