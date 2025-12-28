from django.urls import path

from . import views

urlpatterns = [
    path('', views.welcome),
    path('welcome/', views.welcome),
    path('signup/', views.user_signup),
    path('signin/', views.user_signin),
    path('product/', views.product_list, name='product_list'),
    path('product/create/', views.product_create, name='product_create'),
    path('categories/', views.category_list, name='category_list'),
    path('category/<int:category_id>/products/', views.category_products, name='category_products'),
    path('overview/', views.overview, name='overview'),



]
