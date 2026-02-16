from rest_framework.routers import DefaultRouter
from .views import OrganizationViewSet,PracticeViewSet,PatientViewSet,ClaimViewSet,PaymentViewSet
from django.urls import path,include

router = DefaultRouter()
router.register('organizations', OrganizationViewSet)
router.register('practices', PracticeViewSet)
router.register('patients', PatientViewSet)
router.register('claims', ClaimViewSet)
router.register('payments', PaymentViewSet)

urlpatterns = [
    path('auth/',include(router.urls))
]





