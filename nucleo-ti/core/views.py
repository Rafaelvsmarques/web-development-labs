from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from rest_framework import mixins, permissions, viewsets
from .models import Asset, Ticket
from .serializers import AssetSerializer, TicketSerializer

def assets_for(user):
    return Asset.objects.all() if user.is_staff else Asset.objects.filter(owner=user)

def tickets_for(user):
    return Ticket.objects.all() if user.is_staff else Ticket.objects.filter(requester=user)

class AssetPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and (
            request.method in permissions.SAFE_METHODS or request.user.is_superuser
        )

class AssetViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin,
                   mixins.UpdateModelMixin, viewsets.GenericViewSet):
    serializer_class = AssetSerializer
    permission_classes = [AssetPermission]
    def get_queryset(self):
        return assets_for(self.request.user).order_by("code")

class TicketPermission(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and (
            request.method in permissions.SAFE_METHODS or request.method == "POST" or request.user.is_staff
        )

class TicketViewSet(mixins.CreateModelMixin, mixins.ListModelMixin, mixins.RetrieveModelMixin,
                    mixins.UpdateModelMixin, viewsets.GenericViewSet):
    serializer_class = TicketSerializer
    permission_classes = [TicketPermission]
    def get_queryset(self):
        return tickets_for(self.request.user).order_by("-created_at")
    def perform_create(self, serializer):
        serializer.save(requester=self.request.user, status=Ticket.Status.OPEN)

@login_required
def dashboard(request):
    tickets = tickets_for(request.user)
    return render(request, "core/dashboard.html", {
        "assets": assets_for(request.user).count(),
        "open_count": tickets.filter(status=Ticket.Status.OPEN).count(),
        "progress_count": tickets.filter(status=Ticket.Status.IN_PROGRESS).count(),
        "resolved_count": tickets.filter(status=Ticket.Status.RESOLVED).count(),
        "tickets": tickets.order_by("-created_at")[:15],
    })
