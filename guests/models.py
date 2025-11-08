from django.db import models
from accounts.models import User


class Guest(models.Model):
    RSVP_STATUS_CHOICES = (
        ('pending', 'Pending'),
        ('accepted', 'Accepted'),
        ('declined', 'Declined'),
    )

    MEAL_PREFERENCE_CHOICES = (
        ('regular', 'Regular'),
        ('vegetarian', 'Vegetarian'),
        ('vegan', 'Vegan'),
        ('gluten_free', 'Gluten Free'),
        ('other', 'Other'),
    )

    CATEGORY_CHOICES = (
        ('family', 'Family'),
        ('friends', 'Friends'),
        ('colleagues', 'Colleagues'),
        ('bride_side', "Bride's Side"),
        ('groom_side', "Groom's Side"),
        ('other', 'Other'),
    )

    couple = models.ForeignKey(User, on_delete=models.CASCADE, related_name='guests')
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True, null=True)
    phone = models.CharField(max_length=20, blank=True, null=True)
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    plus_ones = models.IntegerField(default=0)

    # RSVP
    rsvp_status = models.CharField(max_length=20, choices=RSVP_STATUS_CHOICES, default='pending')
    rsvp_date = models.DateTimeField(blank=True, null=True)

    # Preferences
    meal_preference = models.CharField(max_length=20, choices=MEAL_PREFERENCE_CHOICES, default='regular')
    special_requirements = models.TextField(blank=True, null=True)

    # Attendance tracking
    invitation_sent = models.BooleanField(default=False)
    invitation_sent_date = models.DateTimeField(blank=True, null=True)
    invitation_viewed = models.BooleanField(default=False)
    invitation_viewed_date = models.DateTimeField(blank=True, null=True)
    checked_in = models.BooleanField(default=False)
    check_in_time = models.DateTimeField(blank=True, null=True)

    # Seating
    table_number = models.IntegerField(blank=True, null=True)

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['last_name', 'first_name']

    def __str__(self):
        return f"{self.first_name} {self.last_name}"

    @property
    def full_name(self):
        return f"{self.first_name} {self.last_name}"
