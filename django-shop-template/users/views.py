from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.shortcuts import render, redirect
from django.views import View
from .forms import SignUpForm
from django.contrib.auth.mixins import LoginRequiredMixin
from products.models import Product, Saved

class SignUpView(View):
    def get(self, request):
        form = SignUpForm()
        return render(request, 'register.html', {'form':form})

    def post(self, request):
        form = SignUpForm(request.POST, request.FILES)
        if form.is_valid():
            user = form.save(commit=False)
            raw_password = form.cleaned_data.get('password')
            user.set_password(raw_password)
            user.save()
            return redirect('index')
        return render(request, 'register.html', {'form': form})


class LoginView(View):
    def get(self, request):
        form = AuthenticationForm(request=request)
        return render(request, "login.html", {"form": form})

    def post(self, request):
        form = AuthenticationForm(request=request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect("index")
        return render(request,"login.html",{"form": form}, )
    



class ProfileView(LoginRequiredMixin, View):
    def get(self, request):
        # Hozirgi kirib turgan foydalanuvchi: request.user
        user = request.user
        
        # Foydalanuvchi tomonidan yuklangan mahsulotlar
        my_products = Product.objects.filter(user=user)
        
        # Foydalanuvchi saqlab qo'ygan (wishlist) mahsulotlar
        saved_products = Saved.objects.filter(user=user)
        
        context = {
            'user': user,
            'my_products': my_products,
            'saved_products': saved_products,
        }
        return render(request, 'profile.html', context)