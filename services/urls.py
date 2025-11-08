from django.urls import path
from .views import (
    ServiceListCreateView, ServiceDetailView, ServiceImageUploadView,
    PortfolioListCreateView, AvailabilityListCreateView
)

urlpatterns = [
    path('', ServiceListCreateView.as_view(), name='service-list-create'),
    path('<int:pk>/', ServiceDetailView.as_view(), name='service-detail'),
    path('images/upload/', ServiceImageUploadView.as_view(), name='service-image-upload'),
    path('portfolio/<int:provider_id>/', PortfolioListCreateView.as_view(), name='portfolio-list'),
    path('availability/', AvailabilityListCreateView.as_view(), name='availability-list'),
]
