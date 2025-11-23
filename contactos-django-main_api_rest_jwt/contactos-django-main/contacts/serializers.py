from rest_framework import serializers
from .models import Contact, Tag
import re


class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = "__all__"


class ContactSerializer(serializers.ModelSerializer):
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        write_only=True,
        source="tags",
    )

    class Meta:
        model = Contact
        fields = ["id", "name", "email", "phone", "tags", "tag_ids"]

    def validate_phone(self, value):
        # Very simple phone validation: optional + and 9-15 digits
        if not re.match(r"^\+?\d{9,15}$", value):
            raise serializers.ValidationError("Formato de teléfono inválido")
        return value
