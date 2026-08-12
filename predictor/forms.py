from django import forms


class SentimentForm(forms.Form):
    text = forms.CharField(
        label='',
        widget=forms.Textarea(attrs={
            'class': 'form-control',
            'rows': 5,
            'placeholder': 'Type or paste text to analyze sentiment...',
            'maxlength': 2000,
        }),
        max_length=2000,
        error_messages={
            'required': 'Please enter some text to analyze.',
            'max_length': 'Text is too long (max 2000 characters).',
        }
    )

    def clean_text(self):
        text = self.cleaned_data['text'].strip()
        if not text:
            raise forms.ValidationError("Text cannot be empty or just whitespace.")
        return text