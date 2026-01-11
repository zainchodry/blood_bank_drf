from rest_framework.routers import DefaultRouter
from .views import BloodDonationViewSet

router = DefaultRouter()
router.register('', BloodDonationViewSet)

urlpatterns = router.urls
