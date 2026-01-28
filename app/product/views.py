from rest_framework.views import APIView
from rest_framework.response import Response 
from rest_framework import status 

from app.product.models import Product
from app.product.serializers import ProductSerializer 
from app.product.serializers import Models , Category 
from app.product.serializers import ModelsSerializer , CategorySerializer

class ProductListCreateView(APIView):
    def get (self, request):
        products = Product.objects.all().order_by('-created_at')
        serializer = ProductSerializer(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK) 
    
    
class ModelsListCreateView(APIView):
    def get(self, request):
        models = Models.objects.all()
        serializer = ModelsSerializer(models, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK) 
    

class CategoryListCreateView(APIView):
    def get(self, request):
        categories = Category.objects.all()
        serializer = CategorySerializer(categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
 
