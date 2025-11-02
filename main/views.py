from django.shortcuts import render
<<<<<<< HEAD
<<<<<<< HEAD
from django.views.generic import ListView
from .models import Category, Product, Country, Services

class HomePageView(ListView):
    template_name = 'main/index.html'
    model = Product
    context_object_name = 'products'
    
    def get_context_data(self, **kwargs):
        data = super().get_context_data(**kwargs)
        data['categories'] = Category.objects.filter(is_active=True)
        data['countries'] = Country.objects.filter(is_active=True)
        data['services'] = Services.objects.filter(is_active=True)
        data['top'] = Product.objects.all().order_by('-review')[:3]
        data['discount'] = Product.objects.filter(discount__gt = 0)[:5]
        
        
    
=======

def view(request):
    return render(request, 'main/index.html')
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
=======

def view(request):
    return render(request, 'main/index.html')
>>>>>>> 816eedd3df1dac88f95dc9d3d0c46a2f4e9433d1
