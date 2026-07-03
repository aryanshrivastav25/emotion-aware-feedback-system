from django import forms
from .models import Feedback, Faculty

class FeedbackForm(forms.ModelForm):
    faculty = forms.ModelChoiceField(queryset=Faculty.objects.all()),
    empty_label="Select Teacher"

    class Meta:
        model = Feedback
        fields = ['faculty', 'text']