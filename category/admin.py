from django.contrib import admin

from category.models import Category

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('category_name', 'slug', 'description', 'image')
    list_display_links = ('category_name',)
    prepopulated_fields = {'slug': ('category_name',)}
    search_fields = ('category_name', 'description')
    list_filter = ('category_name',)