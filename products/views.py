from django.shortcuts import render
from rest_framework.response import Response 
from rest_framework.decorators import api_view
from .serializers import ProductSerializer
from rest_framework.exceptions import ValidationError
from .models import Product
from rest_framework.generics import ListAPIView, CreateAPIView, DestroyAPIView, \
    RetrieveAPIView, UpdateAPIView, ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework import viewsets
from rest_framework.views import APIView
from rest_framework import status
from rest_framework.exceptions import ValidationError
from rest_framework.generics import GenericAPIView
from django.db.models import Q
from decimal import Decimal
from rest_framework.permissions import IsAuthenticated

# Create your views here.




# class ProductViewSet(viewsets.ModelViewSet):
#     queryset = Product.objects.all()
#     serializer_class = ProductSerializer

class ProductListCreateView(GenericAPIView):
    permission_classes = (IsAuthenticated, )
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    
    def get(self, request):
        # user = request.user
        # print(user.username, '------------------------------')
        search = self.request.query_params.get('search', None)
        price = self.request.query_params.get('price')
        if search:
            product = Product.objects.filter(Q(title__icontains=search) & Q(price__gte=price))
            if product is None:
                data = {
                'status': status.HTTP_400_BAD_REQUEST,
                'message': 'Topilmadi',
                }  
            
                return ValidationError(data)
            serializer = self.get_serializer(product, many=True)
            data = {
                'status': status.HTTP_200_OK,
                'message': 'Products',
                "data": serializer.data
            }
            
            return Response(data)
        product = self.get_queryset()
        serializer = self.get_serializer(product, many=True)
        data = {
                'status': status.HTTP_200_OK,
                'message': 'Products',
                "data": serializer.data
            }
            
        return Response(data)
        
        
    
    
    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            data = {
                'status': status.HTTP_201_CREATED,
                'message': 'Product',
                "data": serializer.data
            }
            return Response(data)
        
        data = {
            'status': status.HTTP_400_BAD_REQUEST,
            'message': 'Eror',
            "desc": serializer.errors
            }
        
        return Response(data)
        
    
class ProductCreateView(APIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    
    
    def post(self, request):
        serializer = self.serializer_class(data=request.data)
        if serializer.is_valid():
            serializer.save()
            data = {
                'status': status.HTTP_201_CREATED,
                'message': 'Product',
                "data": serializer.data
            }
            return Response(data)
        
        data = {
            'status': status.HTTP_400_BAD_REQUEST,
            'message': 'Eror',
            "desc": serializer.errors
            }
        
        return Response(data)

class ProductDetailView(RetrieveUpdateDestroyAPIView):
    serializer_class = ProductSerializer
    queryset = Product.objects.all()
    
    queryset = Product.objects.all()
    serializer_class = ProductSerializer


class ProductDeleteView(DestroyAPIView):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    
    
class ProductUpdateDetailDestroyView(GenericAPIView):
    serializer_class = ProductSerializer
    
    def get_object(self, pk):
        product = Product.objects.filter(pk=pk).first()
        return  product
    
    def put(self, request, pk):
        product = self.get_object(pk)
        serializer = self.get_serializer(product, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            'status': status.HTTP_200_OK,
            'message': 'Product update',
            "data": serializer.data
        }
        return Response(data)
    
    
    def patch(self, request, pk):
        product = self.get_object(pk)
        serializer = self.get_serializer(product, data=request.data, partial=True)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        data = {
            'status': status.HTTP_200_OK,
            'message': 'Product update',
            "data": serializer.data
        }
        
        return Response(data)
    
    def get(self, request, pk):
        user = self.get_object(pk)
        serializer = self.get_serializer(user)
        data = {
            'status': status.HTTP_200_OK,
            'massage':'user',
            'data': serializer.data
        }
        return Response(data)
    
    def delete(self, request, pk):
        user = self.get_object(pk)
        if user is None:
            data = {
                'status': status.HTTP_404_NOT_FOUND,
                'massage': 'User topilmadi',
            }
            raise ValidationError(data)
        user.delete()
        data = {
            'status': status.HTTP_204_NO_CONTENT,
            'massage': 'user ochirlidi',
        }
        return Response(data)









# @api_view(['GET', ])
# def get_info(request):
#     data = {
#         'success': True,
#         "message": 'Hammasi joyida'
#     }
#     return Response(data)


# @api_view(['POST', ])
# def create_product(request):
#     serializer = ProductSerializer(data = request.data)
#     if serializer.is_valid():
#         serializer.save()
        
#         data = {
#             "success": True,
#             "message": "Product yaratildi",
#             "data": serializer.data
#         }
#         return Response(data)
#     raise ValidationError(serializer.errors)

# @api_view(['GET', ])
# def list_product(request):
#     products = Product.objects.all()[::-1]
#     if len(products) == 0:
#         raise ValidationError('Malumot yoq')
#     serializer = ProductSerializer(products, many=True)

#     data = {
#         "success": True,
#         "message": "Products",
#         "data": serializer.data
#     }
#     return Response(data)


# @api_view(['GET', ])
# def detail_product(request, pk):
#     product = Product.objects.filter(pk=pk).first()
#     if product is None:
#         raise ValidationError('Malumot topilmadi')
#     serializer = ProductSerializer(product)

#     data = {
#         "success": True,
#         "message": "Product",
#         "data": serializer.data
#     }
#     return Response(data)


# @api_view(['PUT',])
# def update_product(request, pk):
#     product = Product.objects.filter(pk=pk).first()
#     if product is None:
#         raise ValidationError('Malumot topilmadi')
    
#     serializer = ProductSerializer(product, request.data)
#     if serializer.is_valid():
#         serializer.save()
        
#         data = {
#             "success": True,
#             "message": "Product yangilandi",
#             "data": serializer.data
#         }
#         return Response(data)
#     raise ValidationError(serializer.errors)



# @api_view(['PATCH', ])
# def patch_product(request, pk):
#     product = Product.objects.filter(pk=pk).first()
#     if product is None:
#         raise ValidationError('Malumot topilmadi')
    
#     serializer = ProductSerializer(product, request.data, partial=True)
#     if serializer.is_valid():
#         serializer.save()
        
#         data = {
#             "success": True,
#             "message": "Product yangilandi",
#             "data": serializer.data
#         }
#         return Response(data)
#     raise ValidationError(serializer.errors)


# @api_view(['DELETE',])
# def delete_product(request,pk):
#     product = Product.objects.filter(pk=pk).first()
#     if product is None:
#         raise ValidationError('Malumot topilmadi')
#     product.delete()
#     data = {
#             'success': True,
#             'massege': 'produc ochirildi',
#         }
#     return Response(data)






