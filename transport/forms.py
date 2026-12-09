
from django import forms
from .models import Booking


class BookingForm(forms.ModelForm):

    class Meta:
        model = Booking
        fields = ['seats_requested']

        widgets = {
            'seats_requested': forms.NumberInput(
                attrs={'min': 1}
            )
        }

    def clean_seats_requested(self):
        seats = self.cleaned_data['seats_requested']

        if seats < 1:
            raise forms.ValidationError(
                "You must request at least one seat."
            )

        return seats
