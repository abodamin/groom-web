from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
from .models import Review
from .serializers import ReviewSerializer
from bookings.models import Booking


class ReviewListCreateView(generics.ListCreateAPIView):
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        provider_id = self.request.query_params.get('provider_id')
        if provider_id:
            return Review.objects.filter(provider_id=provider_id)
        return Review.objects.all()

    def perform_create(self, serializer):
        booking = Booking.objects.get(id=self.request.data['booking'])
        serializer.save(client=self.request.user, provider=booking.service.provider)


class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [IsAuthenticated]
