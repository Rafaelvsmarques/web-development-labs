from rest_framework import viewsets, filters
from .models import Asset
from .serializers import AssetSerializer
class AssetViewSet(viewsets.ModelViewSet):
    queryset=Asset.objects.all()
    serializer_class=AssetSerializer
    filter_backends=[filters.SearchFilter]
    search_fields=["tag","name","location"]
    def get_queryset(self):
        qs=super().get_queryset()
        state=self.request.query_params.get("state")
        return qs.filter(state=state) if state else qs
