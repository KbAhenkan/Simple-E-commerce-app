from django.shortcuts import render, redirect
from .models import Product
from .forms import ProductForm, RegisterForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
# Create your views here.

# Register View
def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get("username")
            password = form.cleaned_data.get("password")
            user = User.objects.create_user(username=username, password=password)
            login(request, user)
            return redirect('home')
        else:
            return render(request, 'auth/register.html', {'form':form})
    else:
        form = RegisterForm()
        return render(request, 'auth/register.html', {'form':form})


# Login View
def login_view(request):
    error_message = None
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")
        user = authenticate(username=username, password=password)
        if user is not None:
            login(request, user)
            next_url = request.POST.get('next') or request.GET.get('next') or 'home'
            return redirect(next_url)
        else:
            error_message = "Invalid Credentials!"
    return render(request, 'auth/login.html', {'error':error_message})

# Logout View
def logout_view(request):
    if request.method == "POST":
        logout(request)
        return redirect('login')
    else:
        return redirect('home')


# Home View
@login_required
def home_view(request):
    return render(request, 'normal/home.html')

# Create View
def create_view(request):
    if request.method == "POST":
        form =  ProductForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
        else:
            return render(request, 'normal/create.html', {'form':form})
    else:
        form = ProductForm()
        return render(request, 'normal/create.html', {'form': form})

# Read View
def read_view(request):
    lists =  Product.objects.all()
    return render(request, 'normal/product.html', {'lists':lists})
    
# Delete View
def delete_view(request, customer_id):
    product = Product.objects.get(customer_id=customer_id)
    if request.method == "POST":
        product.delete()
        return redirect('read')
    return render(request, 'normal/confirm_delete.html', {'product':product})


