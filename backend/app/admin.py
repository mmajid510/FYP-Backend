from django.contrib import admin
from .models import ProductListing

# Register your models here.
@admin.register(ProductListing)
class ProductListingAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'description', 'price', 'competitor_price', 'status', 'number_of_reviews', 'average_rating', 'category')
    search_fields = ('name', 'description')