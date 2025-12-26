from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    follows = models.ManyToManyField("self", related_name='followers')
    followers = models.ManyToManyField("self", related_name='following')

    def subscribe(self, user):
        self.follows.add(user)
        user.followers.add(self)

    def unsubscribe(self, user):
        self.follows.remove(user)
        user.followers.remove(self)
