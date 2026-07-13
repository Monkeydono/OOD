from django import forms

from .models import Quote


class QuoteForm(forms.ModelForm):
    class Meta:
        model = Quote
        fields = ["text", "location", "submitted_by"]
        widgets = {
            "text": forms.Textarea(
                attrs={"rows": 3, "placeholder": "What did you hear?"}
            ),
            "location": forms.TextInput(
                attrs={"placeholder": "Where? e.g. Canteen, Lab 3"}
            ),
            "submitted_by": forms.TextInput(
                attrs={"placeholder": "Your name (optional)"}
            ),
        }
