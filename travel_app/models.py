from django.db import models
from django.contrib.auth.models import User

class TravelPlan(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True
    )

    title = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    description = models.TextField()
    start_date = models.DateField()
    end_date = models.DateField()
    budget = models.DecimalField(max_digits=10, decimal_places=2)
    travelers = models.PositiveIntegerField()
    status = models.CharField(max_length=20, default='Planned')

    def __str__(self):
        return self.title