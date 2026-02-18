from django.urls import path
# from .views import create_product, list_product, detail_product,update_product ,\
#     patch_product, delete_product

from .views import ProductListCreateView, ProductCreateView, ProductDetailView, \
    ProductDeleteView, ProductUpdateDetailDestroyView


urlpatterns = [
    path('list/', ProductListCreateView.as_view()),
    path('create/', ProductCreateView.as_view()),
    path('detail/<int:pk>', ProductDetailView.as_view()),
    path('update/<int:pk>', ProductUpdateDetailDestroyView.as_view()),
    # path('patch-update/<int:pk>', patch_product),
    path('delete/<int:pk>', ProductDeleteView.as_view()),
]


# from rest_framework import routers
# from .views import ProductViewSet

# router = routers.SimpleRouter()
# router.register(r'product-w', ProductViewSet)
# urlpatterns = router.urls



