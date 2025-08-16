from django.contrib import admin
from .models import Product

# Register your models here.

class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price_in_paise', 'stock_quantity', 'created_at')
    list_filter = ('created_at', )
    search_fields = ('name', )
    ordering = ('-created_at', )


admin.site.register(Product, ProductAdmin)