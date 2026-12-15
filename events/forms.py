from django import forms

class TicketForm(forms.Form):
    quantity = forms.IntegerField(min_value=1, label="How many tickets?")
