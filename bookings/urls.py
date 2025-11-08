from django.urls import path
from .views import BookingListCreateView, BookingDetailView, PaymentListCreateView

urlpatterns = [
    path('', BookingListCreateView.as_view(), name='booking-list-create'),
    path('<int:pk>/', BookingDetailView.as_view(), name='booking-detail'),
    path('<int:booking_id>/payments/', PaymentListCreateView.as_view(), name='payment-list'),
]
