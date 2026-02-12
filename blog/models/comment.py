from django.db import models
from core.models import TimeStampedModelMixin


class Comment(TimeStampedModelMixin):
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    user = models.ForeignKey(to="account.User", on_delete=models.CASCADE)
    post = models.ForeignKey(to="blog.Post", on_delete=models.CASCADE, related_name='comments')
    text = models.TextField()

