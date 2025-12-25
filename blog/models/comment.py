from django.db import models
from core.models import TimeStampedModelMixin


class Comment(TimeStampedModelMixin):
    user = models.ForeignKey(to="account.User", on_delete=models.CASCADE)
    post = models.ForeignKey(to="blog.Post", on_delete=models.CASCADE, related_name='comments')
    content = models.TextField()

