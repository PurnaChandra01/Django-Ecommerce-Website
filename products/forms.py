from django import forms
from products.models import Review

class ReviewForm(forms.ModelForm):
    class Meta:
        model = Review
        fields = ['rating', 'comment']

        widgets = {
            'rating' : forms.Select(
                choices=[
                    (1, '1 star'),
                    (2, '2 star'),
                    (3, '3 star'),
                    (4, '4 star'),
                    (5, '5 star'),
                ]
            ),
            'comment' : forms.Textarea(attrs={
                'rows' : 4,
                'placeholder' : 'Write your review here....'
            }),
        }