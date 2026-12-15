from django import forms

from .models import GuestbookEntry


class GuestbookEntryForm(forms.ModelForm):
    class Meta:
        model = GuestbookEntry
        fields = ('full_name', 'email', 'text')
        widgets = {
            'full_name': forms.TextInput(attrs={
                'class': 'input',
                'autocomplete': 'name',
            }),
            'email': forms.EmailInput(attrs={
                'class': 'input',
                'autocomplete': 'email',
            }),
            'text': forms.Textarea(attrs={
                'class': 'input',
                'rows': 6,
            }),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.label_suffix = ''
