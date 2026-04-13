from django.shortcuts import render
from django.views import View
from .models import Category, Product
from .service import category_all, discount_desc, category_unique_product, get_best_sellers, get_recommendations
# Create your views here.


class IndexView(View):
    def get(self, request):
        newest_products = Product.objects.all().order_by("-created_at")[:6]
        context = {
            'newest_products':newest_products,
            'categories': category_all(),
            'discount_desc': discount_desc(),
            'category_unique_product': category_unique_product(),
            'best_sellers': get_best_sellers(),
            "recommendations": get_recommendations(request.user)

        }
        
        return render(request, "index.html", context=context)