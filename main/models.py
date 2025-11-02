from django.db import models
from django.db.models import TextChoices
from django.core.validators import MinValueValidator, MaxValueValidator

class ColorChoices(TextChoices):
    BLACK = ('black', 'Black')
    WHITE = ('white', 'White')
    RED = ('red', 'Red')
    BLUE = ('blue', 'Blue')
    GREEN = ('green', 'Green')
    YELLOW = ('yellow', 'Yellow')
    ORANGE = ('orange', 'Orange')
    PURPLE = ('purple', 'Purple')
    PINK = ('pink', 'Pink')
    BROWN = ('brown', 'Brown')
    GRAY = ('gray', 'Gray')
    
class DeliveryTimeChoices(TextChoices):
    ONE_DAY = ('1_day', '1 Day')
    TWO_DAYS = ('2_days', '2 Days')
    THREE_DAYS = ('3_days', '3 Days')
    ONE_WEEK = ('1_week', '1 Week')
    TWO_WEEKS = ('2_weeks', '2 Weeks')
    ONE_MONTH = ('1_month', '1 Month')
    
class SizeChoices(TextChoices):
    S = ('S', 'Small')
    M = ('M', 'Medium')
    L = ('L', 'Large')
    XL = ('XL', 'Extra Large')
    XXL = ('XXL', 'Double Extra Large')
    XXXL = ('XXXL', 'Triple Extra Large')
    

class Category(models.Model):
    name = models.CharField(max_length=50)
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='image/category')
<<<<<<< HEAD
<<<<<<< HEAD
    is_active = models.BooleanField(default=True)
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
    
    def __str__(self):
        return self.name


class SubCategory(models.Model):
    name = models.CharField(max_length=100)
    image = models.ImageField(upload_to='image/sub-category')
    color = models.CharField(max_length=50, choices=ColorChoices.choices, default=ColorChoices.GREEN)
    category = models.ForeignKey("Category", on_delete=models.CASCADE, related_name='subcategories')
<<<<<<< HEAD
<<<<<<< HEAD
    is_active = models.BooleanField(default=True)
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
    
    def __str__(self):
        return self.name
    
class Country(models.Model):
    name = models.CharField(max_length=100)
    icon = models.FileField(upload_to='image/flag/')
<<<<<<< HEAD
<<<<<<< HEAD
    is_active = models.BooleanField(default=True)
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
    
    def __str__(self):
        return self.name
    
class Product(models.Model):
    title = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=8, decimal_places=2)
    description = models.TextField()
    main_image = models.ImageField(upload_to='image/product')
    color = models.CharField(max_length=50, choices=ColorChoices.choices, default=ColorChoices.GREEN)
    quantity = models.PositiveIntegerField(default=1)
    country = models.ForeignKey('Country', on_delete=models.CASCADE, related_name='products')
    guarantee = models.PositiveSmallIntegerField(default=1)
    delivery_time = models.CharField(max_length=100, choices=DeliveryTimeChoices.choices, default=DeliveryTimeChoices.ONE_WEEK)
    review = models.PositiveIntegerField(default=0)
    size = models.CharField(max_length=100, choices=SizeChoices.choices, blank=True, null=True)
    discount = models.PositiveSmallIntegerField(default=0, validators=[MinValueValidator(0), MaxValueValidator(100)])
    star = models.PositiveSmallIntegerField(default=5, validators=[MinValueValidator(0), MaxValueValidator(5)])
    recomended = models.BooleanField(default=False)
    company = models.CharField(max_length=100)
    subcatergory = models.ForeignKey("SubCategory", on_delete=models.CASCADE, related_name='products')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
<<<<<<< HEAD
<<<<<<< HEAD
    is_active = models.BooleanField(default=True)
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
    
    def __str__(self):
        return self.title
    
class ProductImage(models.Model):
    name = models.CharField(max_length=100)
    image = models.FileField(upload_to='image/product/')
    product = models.ForeignKey("Product", on_delete=models.CASCADE, related_name='images')
    created_at = models.DateTimeField(auto_now_add=True)
    
<<<<<<< HEAD
<<<<<<< HEAD
=======
    
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======
    
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
    def __str__(self):
        return self.name
    
    
class Services(models.Model):
    name = models.CharField(max_length=100)
    image = models.FileField(upload_to='image/services/')
    description = models.TextField()
<<<<<<< HEAD
<<<<<<< HEAD
    is_active = models.BooleanField(default=True)
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
    
    def __str__(self):
        return self.name