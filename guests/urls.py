from django.urls import path
from .views import GuestListCreateView, GuestDetailView, GuestBulkCreateView, GuestCheckInView

urlpatterns = [
    path('', GuestListCreateView.as_view(), name='guest-list-create'),
    path('<int:pk>/', GuestDetailView.as_view(), name='guest-detail'),
    path('bulk-create/', GuestBulkCreateView.as_view(), name='guest-bulk-create'),
    path('<int:pk>/check-in/', GuestCheckInView.as_view(), name='guest-check-in'),
]
