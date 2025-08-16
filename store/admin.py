from django.contrib import admin
from .models import Product

@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('product_name', 'category', 'price', 'stock', 'is_active', 'created_at', 'updated_at')
    list_display_links = ('product_name',)
    list_filter = ('category', 'is_active', 'created_at', 'updated_at')
    search_fields = ('product_name', 'description', 'category__category_name')
    list_editable = ('price', 'stock', 'is_active')
    prepopulated_fields = {'slug': ('product_name',)}
    readonly_fields = ('created_at', 'updated_at')
    ordering = ('-created_at',)
    list_per_page = 20
    
    fieldsets = (
        ('Product Information', {
            'fields': ('product_name', 'slug', 'description')
        }),
        ('Pricing & Inventory', {
            'fields': ('price', 'stock', 'is_active')
        }),
        ('Category & Media', {
            'fields': ('category', 'images')
        }),
        ('Timestamps', {
            'fields': ('created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
    )
    
    # Custom actions
    actions = ['make_active', 'make_inactive']
    
    def make_active(self, request, queryset):
        queryset.update(is_active=True)
        self.message_user(request, f"{queryset.count()} products were successfully marked as active.")
    make_active.short_description = "Mark selected products as active"
    
    def make_inactive(self, request, queryset):
        queryset.update(is_active=False)
        self.message_user(request, f"{queryset.count()} products were successfully marked as inactive.")
    make_inactive.short_description = "Mark selected products as inactive"
