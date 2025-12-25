from django import forms
from blog.models import Comment


class PostForm(forms.Form):
    content = forms.CharField()


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']

