from django.urls import path
from app.product.views import ProductListAPIView , CategoryListAPIView , ModelListAPIView   

urlpatterns = [
    path("products/", ProductListAPIView.as_view(), name='product-list'),
    path("models/", ModelListAPIView.as_view(), name='model-list'),
    path("categories/", CategoryListAPIView.as_view(), name='category-list')
]
