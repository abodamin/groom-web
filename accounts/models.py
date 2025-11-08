from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    USER_TYPE_CHOICES = (
        ('couple', 'Couple/Client'),
        ('provider', 'Service Provider'),
        ('admin', 'Admin'),
    )

    user_type = models.CharField(max_length=20, choices=USER_TYPE_CHOICES)
    phone = models.CharField(max_length=20, blank=True, null=True)
    profile_picture = models.ImageField(upload_to='profiles/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.username} ({self.user_type})"


class CoupleProfile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='couple_profile')
    partner_name = models.CharField(max_length=100, blank=True, null=True)
    wedding_date = models.DateField(blank=True, null=True)
    budget = models.DecimalField(max_digits=10, decimal_places=2, blank=True, null=True)
    location = models.CharField(max_length=200, blank=True, null=True)
    guest_count = models.IntegerField(blank=True, null=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"


class ServiceProvider(models.Model):
    CATEGORY_CHOICES = (
        ('photographer', 'Photographer & Videographer'),
        ('venue', 'Wedding Venue'),
        ('car_rental', 'Car Rental Service'),
        ('barbershop', 'Barbershop'),
        ('makeup', 'Makeup Artist'),
        ('other', 'Other'),
    )

    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='provider_profile')
    business_name = models.CharField(max_length=200)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    description = models.TextField()
    address = models.TextField()
    city = models.CharField(max_length=100)
    state = models.CharField(max_length=100)
    zip_code = models.CharField(max_length=20)
    is_verified = models.BooleanField(default=False)
    is_premium = models.BooleanField(default=False)
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    total_reviews = models.IntegerField(default=0)

    def __str__(self):
        return f"{self.business_name} - {self.category}"
