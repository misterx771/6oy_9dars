from django.contrib import admin
<<<<<<< HEAD
<<<<<<< HEAD
from .models import (
    Category,
    Product, 
    Country,
    Services,
    SubCategory,
    ProductImage
)

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active',)
    search_fields = ('name',)
    list_filter = ('is_active',)
    
@admin.register(SubCategory)
class SubCategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'category', 'is_active')
    search_fields = ('name', 'category__name')
    list_filter = ('is_active', 'category')
    
@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('title', 'subcatergory', 'price', 'discount', 'review', 'is_active',)
    search_fields = ('title', 'category__name')
    list_filter = ('is_active', 'subcatergory')
    
@admin.register(ProductImage)
class ProductImageAdmin(admin.ModelAdmin):
    list_display = ('product', 'image',)
    search_fields = ('product__name',)
    
@admin.register(Country)
class CountryAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active',)
    search_fields = ('name',)
    list_filter = ('is_active',)
    
@admin.register(Services)
class ServicesAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active',)
    search_fields = ('name',)
    list_filter = ('is_active',)
    

=======

# Register your models here.
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======

# Register your models here.
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
