from rest_framework import viewsets, permissions
from .models import Contact, Tag
from .serializers import ContactSerializer, TagSerializer


class TagViewSet(viewsets.ModelViewSet):
    queryset = Tag.objects.all().order_by("name")
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAuthenticated]


class ContactViewSet(viewsets.ModelViewSet):
    queryset = Contact.objects.all().order_by("name")
    serializer_class = ContactSerializer
    permission_classes = [permissions.IsAuthenticated]
