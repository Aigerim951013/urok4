from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from .models import Product
from .serializers import ProductSerializer

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all().order_by("-id")
    serializer_class = ProductSerializer

    @action(detail=True, methods=["post"], url_path="ban")
    def ban(self, request, pk=None):
        product = self.get_object()
        product.is_banned = True
        product.save(update_fields=["is_banned"])
        return Response(self.get_serializer(product).data, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"], url_path="unban")
    def unban(self, request, pk=None):
        product = self.get_object()
        product.is_banned = False
        product.save(update_fields=["is_banned"])
        return Response(self.get_serializer(product).data, status=status.HTTP_200_OK)
