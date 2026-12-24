from rest_framework import serializers
from .models import Asset
class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model=Asset
        fields=["id","tag","name","location","state","updated_at"]
        read_only_fields=["id","updated_at"]
    def validate_tag(self,value):
        value=value.strip().upper()
        if not value or not all(c.isascii() and (c.isalnum() or c in "-_") for c in value):
            raise serializers.ValidationError("Código inválido")
        qs=Asset.objects.filter(tag=value)
        if self.instance: qs=qs.exclude(pk=self.instance.pk)
        if qs.exists(): raise serializers.ValidationError("Código já cadastrado")
        return value
