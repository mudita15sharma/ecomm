from django.shortcuts import render, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
import json
from django.db.models import Sum
from .models import Category, Product
from .service.user_service import UserService
from .service.product_service import ProductService



def welcome(request):
    return render(request,'welcome.html')

def user_signup(request):
    message = ""
    if request.method == "POST":
        data = {}
        data['firstname'] = request.POST.get('firstname')
        data['lastname'] = request.POST.get('lastname')
        data['loginid'] = request.POST.get('loginid')
        data['password'] = request.POST.get('password')
        data['dob'] = request.POST.get('dob')
        data['address'] = request.POST.get('address')
        service = UserService()
        service.add(data)
        message = "User Registered Successfully..!!"
    return render(request, 'registration.html', {'message': message})


def user_signin(request):
    message = ''
    if request.method == "POST":
        loginid = request.POST.get('loginid')
        password = request.POST.get('password')
        service = UserService()
        user_data = service.auth(loginid, password)
        if len(user_data) != 0:
            request.session['firstname'] = user_data[0].get('firstname')
            return redirect('/indutrading/welcome')
        else:
            message = 'login & password is invalid'
    return render(request, 'login.html', {'message': message})


def product_create(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        price = request.POST.get('price')
        purchase_date = request.POST.get('purchase_date')
        stock = request.POST.get('stock',0)
        category_id = request.POST.get('category')

        ProductService.create_product(name, price,purchase_date, stock, category_id)
        return redirect('product_create')

    categories = Category.objects.all()
    return render(request, 'product/create.html', {
        'categories': categories
    })


def category_list(request):
    categories = Category.objects.all()
    return render(request, 'category/list.html', {
        'categories': categories
    })

def product_list(request):
    products = ProductService.get_all_products()
    return render(request, 'product/list.html', {
        'products': products
    })

def category_products(request, category_id):
    category = Category.objects.get(id=category_id)
    products = ProductService.get_products_by_category(category_id)

    return render(request, 'product/category_products.html', {
        'category': category,
        'products': products
    })


def overview(request):
    total_categories = Category.objects.count()
    total_products = Product.objects.count()
    total_stock = Product.objects.aggregate(Sum('stock'))['stock__sum'] or 0

    return render(request, 'overview.html', {
        'total_categories': total_categories,
        'total_products': total_products,
        'total_stock': total_stock
    })

