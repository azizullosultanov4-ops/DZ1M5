from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

from app.product.models import Category, Models, Product
from app.product.serializers import (
    CategorySerializer,
    ModelsSerializer,
    ProductSerializer
)


class CategoryListAPIView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ModelsListAPIView(APIView):
    def get(self, request):
        models = Models.objects.all()
        serializer = ModelsSerializer(models, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class ProductListAPIView(APIView):
    def get(self, request):
        products = Product.objects.all().order_by("-created_at")
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
