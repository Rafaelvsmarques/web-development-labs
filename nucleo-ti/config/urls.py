from django.contrib import admin
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from core.views import AssetViewSet, TicketViewSet, dashboard

router = DefaultRouter()
router.register("assets", AssetViewSet, basename="asset")
router.register("tickets", TicketViewSet, basename="ticket")
urlpatterns = [
    path("", dashboard, name="dashboard"),
    path("accounts/", include("django.contrib.auth.urls")),
    path("admin/", admin.site.urls),
    path("api/v1/", include(router.urls)),
    path("api-auth/", include("rest_framework.urls")),
]
