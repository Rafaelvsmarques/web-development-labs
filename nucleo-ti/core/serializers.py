from rest_framework import serializers
from .models import Asset, Ticket

class AssetSerializer(serializers.ModelSerializer):
    class Meta:
        model = Asset
        fields = ["id", "code", "name", "owner", "active"]

class TicketSerializer(serializers.ModelSerializer):
    class Meta:
        model = Ticket
        fields = ["id", "title", "description", "asset", "requester", "status", "created_at"]
        read_only_fields = ["requester", "created_at"]

    def get_fields(self):
        fields = super().get_fields()
        user = self.context["request"].user
        if not user.is_staff:
            fields["status"].read_only = True
        # Restrict the relation to the requester's assets, including option lists.
        qs = Asset.objects.filter(active=True)
        fields["asset"].queryset = qs if user.is_staff else qs.filter(owner=user)
        return fields

    def validate_status(self, value):
        if self.instance is None:
            if value != Ticket.Status.OPEN:
                raise serializers.ValidationError("Novos chamados começam abertos.")
        elif value != self.instance.status:
            transitions = {
                Ticket.Status.OPEN: [Ticket.Status.IN_PROGRESS],
                Ticket.Status.IN_PROGRESS: [Ticket.Status.RESOLVED],
                Ticket.Status.RESOLVED: [],
            }
            if value not in transitions[self.instance.status]:
                raise serializers.ValidationError("Transição inválida.")
        return value
