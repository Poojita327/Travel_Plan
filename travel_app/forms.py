from django import forms
from .models import TravelPlan

class TravelPlanForm(forms.ModelForm):
    class Meta:
        model = TravelPlan
        fields = [
            'title',
            'destination',
            'description',
            'start_date',
            'end_date',
            'budget',
            'travelers',
            'status'
        ]