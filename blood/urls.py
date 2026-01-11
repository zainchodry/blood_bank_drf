from rest_framework.routers import DefaultRouter
from .views import BloodGroupViewSet, BloodStockViewSet

router = DefaultRouter()
router.register('groups', BloodGroupViewSet, basename='groups')
router.register('stock', BloodStockViewSet, basename='stock')

urlpatterns = router.urls
