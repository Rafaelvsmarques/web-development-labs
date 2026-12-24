from django.urls import include,path
from rest_framework.routers import DefaultRouter
from inventory.views import AssetViewSet
router=DefaultRouter()
router.register("assets",AssetViewSet)
urlpatterns=[path("api/",include(router.urls)),path("api-auth/",include("rest_framework.urls"))]
