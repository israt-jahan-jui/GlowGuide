
from django.db import models
from django.contrib.auth.models import User


class UserProfile(models.Model):

    SKIN_CHOICES = [
        ('oily', 'Oily'),
        ('dry', 'Dry'),
        ('combination', 'Combination'),
        ('normal', 'Normal'),
        ('sensitive', 'Sensitive'),
    ]

    SKIN_CONCERNS = [
        ('acne', 'Acne'),
        ('dark_spots', 'Dark Spots'),
        ('pigmentation', 'Pigmentation'),
        ('dryness', 'Dryness'),
        ('wrinkles', 'Wrinkles'),
        ('none', 'No Major Concern'),
    ]

    HAIR_CHOICES = [
        ('straight', 'Straight'),
        ('wavy', 'Wavy'),
        ('curly', 'Curly'),
        ('coily', 'Coily'),
    ]

    HAIR_CONCERNS = [
        ('hair_fall', 'Hair Fall'),
        ('dandruff', 'Dandruff'),
        ('dryness', 'Dry Hair'),
        ('frizz', 'Frizzy Hair'),
        ('damage', 'Damaged Hair'),
        ('none', 'No Major Concern'),
    ]

    SCALP_CHOICES = [
        ('oily', 'Oily'),
        ('dry', 'Dry'),
        ('normal', 'Normal'),
        ('sensitive', 'Sensitive'),
    ]

    POROSITY_CHOICES = [
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('unknown', 'Not Sure'),
    ]

    BUDGET_CHOICES = [
        ('500-1000', '৳500 - ৳1000'),
        ('1000-2000', '৳1000 - ৳2000'),
        ('2000-3000', '৳2000 - ৳3000'),
        ('3000+', 'Above ৳3000'),
    ]

    CURRENCY_CHOICES = [
        ('BDT', 'BDT - Bangladeshi Taka'),
        ('USD', 'USD - US Dollar'),
        ('INR', 'INR - Indian Rupee'),
        ('GBP', 'GBP - British Pound'),
        ('EUR', 'EUR - Euro'),
        ('CAD', 'CAD - Canadian Dollar'),
        ('AUD', 'AUD - Australian Dollar'),
        ('Other', 'Other'),
    ]

    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='profile'
    )

    # Skin information
    skin_type = models.CharField(
        max_length=20,
        choices=SKIN_CHOICES
    )

    skin_concern = models.CharField(
        max_length=30,
        choices=SKIN_CONCERNS
    )

    # Hair information
    hair_type = models.CharField(
        max_length=20,
        choices=HAIR_CHOICES
    )

    hair_concern = models.CharField(
        max_length=30,
        choices=HAIR_CONCERNS
    )

    scalp_type = models.CharField(
        max_length=20,
        choices=SCALP_CHOICES,
        default='normal'
    )

    hair_porosity = models.CharField(
        max_length=20,
        choices=POROSITY_CHOICES,
        default='unknown'
    )

    # Location information
    country = models.CharField(
        max_length=100,
        blank=True
    )

    city = models.CharField(
        max_length=100,
        blank=True
    )

    latitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True
    )

    longitude = models.DecimalField(
        max_digits=9,
        decimal_places=6,
        null=True,
        blank=True
    )

    preferred_currency = models.CharField(
        max_length=10,
        choices=CURRENCY_CHOICES,
        default='BDT'
    )

    monthly_budget = models.CharField(
        max_length=20,
        choices=BUDGET_CHOICES
    )

    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Beauty Profile"
