from django.urls import path
from app.product.views import (
    CategoryListAPIView,
    ModelsListAPIView,
    ProductListAPIView
)

urlpatterns = [
    path('categories/', CategoryListAPIView.as_view(), name='category-list'),
    path('models/', ModelsListAPIView.as_view(), name='models-list'),
    path('products/', ProductListAPIView.as_view(), name='product-list'),
]
