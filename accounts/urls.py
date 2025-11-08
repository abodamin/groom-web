from django.urls import path
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .views import (
    RegisterView, UserProfileView, CoupleProfileView,
    ServiceProviderView, ServiceProviderCreateView, LogoutView
)

urlpatterns = [
    # Authentication
    path('register/', RegisterView.as_view(), name='register'),
    path('login/', TokenObtainPairView.as_view(), name='login'),
    path('token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('logout/', LogoutView.as_view(), name='logout'),

    # Profile management
    path('profile/', UserProfileView.as_view(), name='user-profile'),
    path('couple-profile/', CoupleProfileView.as_view(), name='couple-profile'),
    path('provider-profile/', ServiceProviderView.as_view(), name='provider-profile'),
    path('provider-profile/create/', ServiceProviderCreateView.as_view(), name='provider-profile-create'),
]
