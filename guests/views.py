from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView
from django_filters.rest_framework import DjangoFilterBackend
from .models import Guest
from .serializers import GuestSerializer, GuestBulkCreateSerializer


class GuestListCreateView(generics.ListCreateAPIView):
    serializer_class = GuestSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['category', 'rsvp_status', 'checked_in']

    def get_queryset(self):
        return Guest.objects.filter(couple=self.request.user)

    def perform_create(self, serializer):
        serializer.save(couple=self.request.user)


class GuestDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = GuestSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Guest.objects.filter(couple=self.request.user)


class GuestBulkCreateView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = GuestBulkCreateSerializer(data=request.data, context={'request': request})
        if serializer.is_valid():
            serializer.save()
            return Response({'message': 'Guests created successfully'}, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class GuestCheckInView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        from django.utils import timezone
        try:
            guest = Guest.objects.get(pk=pk, couple=request.user)
            guest.checked_in = True
            guest.check_in_time = timezone.now()
            guest.save()
            return Response(GuestSerializer(guest).data)
        except Guest.DoesNotExist:
            return Response({'error': 'Guest not found'}, status=status.HTTP_404_NOT_FOUND)
