from rest_framework import viewsets
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Product
from .serializers import ProductSerializer
from .services import create_checkout_session

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer

    @action(detail=True, methods=['post'])
    def checkout(self, request, pk=None):
        product = self.get_object()
        checkout_url = create_checkout_session(product)
        return Response({'checkout_url': checkout_url})