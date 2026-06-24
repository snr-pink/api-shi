from rest_framework import serializers
from .models import WikiPage,WikiRevision
class WikiRevisionSerializer(serializers.ModelSerializer):
    class Meta: model=WikiRevision; fields="__all__"
class WikiPageSerializer(serializers.ModelSerializer):
    class Meta:
        model=WikiPage
        fields="__all__"
        read_only_fields=("created_by","created_at","updated_at")
