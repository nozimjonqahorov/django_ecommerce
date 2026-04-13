from .models import Category, Product, RecentlyProduct
from django.db.models import Count


def category_all(offset=None, limit=None):
    query = Category.objects.all().order_by('-')
    if limit and offset is None:
        return query[:limit]
    if limit and offset:
        return query[offset:limit]
    return query


def category_all(limit=None, offset=None):
    # Tartiblash uchun 'title' yoki 'created_at' kabi maydon kiriting
    query = Category.objects.all().order_by('-title') 
    if limit is not None:
        start = offset if offset else 0
        return query[start:start+limit]
    return query


def discount_desc(offset=None, limit=None):
    query = Product.objects.all().order_by('-discount')
    if limit and offset is None:
        return query[:limit]
    if limit and offset:
        return query[offset:limit]
    
    return query
        

def category_unique_product():
    # Har bir kategoriya uchun bittadan mahsulotni ro'yxatga yig'amiz
    unique_products = []
    for category in category_all():
        product = Product.objects.filter(category=category).first()
        if product:
            unique_products.append(product)
    return unique_products

def get_best_sellers():
    return Product.objects.annotate(
        views_count=Count('productview')
    ).order_by('-views_count')[:5] # Eng ko'p ko'rilgan 5 tasini olamiz

def get_recommendations(user):
    # 1. Foydalanuvchi login qilganini tekshiramiz
    if user.is_authenticated:
        # Tizimga kirgan foydalanuvchi uchun oxirgi ko'rgan mahsulotini qidiramiz
        last_viewed = RecentlyProduct.objects.filter(user=user).order_by('-created_at').first()
        
        if last_viewed:
            #oxirgi korgan mahsulotiga tegishli kategoriyadagi boshqa mahsulotlarni taklif beramiz
            return Product.objects.filter(
                category=last_viewed.product.category
            ).exclude(id=last_viewed.product.id).order_by('?')[:5]
            
    # 2. Agar foydalanuvchi anonim bo'lsa YOKI hali birorta mahsulot ko'rmagan bo'lsa
    return Product.objects.all().order_by('?')[:5]