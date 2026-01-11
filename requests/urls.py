from rest_framework.routers import DefaultRouter
from .views import BloodRequestViewSet

router = DefaultRouter()
router.register('', BloodRequestViewSet)

urlpatterns = router.urls
