from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Booking, Payment
from .serializers import BookingSerializer, PaymentSerializer


class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.user_type == 'couple':
            return Booking.objects.filter(client=user)
        elif user.user_type == 'provider':
            return Booking.objects.filter(service__provider__user=user)
        return Booking.objects.none()

    def perform_create(self, serializer):
        serializer.save(client=self.request.user)


class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = BookingSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.user_type == 'couple':
            return Booking.objects.filter(client=user)
        elif user.user_type == 'provider':
            return Booking.objects.filter(service__provider__user=user)
        return Booking.objects.none()


class PaymentListCreateView(generics.ListCreateAPIView):
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        booking_id = self.kwargs.get('booking_id')
        return Payment.objects.filter(booking_id=booking_id)
