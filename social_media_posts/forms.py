from django import forms
from .models import SocialMediaPost as Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']  # Adjust fields as necessary
        widgets = {
            'content': forms.Textarea(attrs={'rows': 4, 'cols': 40}),
        }