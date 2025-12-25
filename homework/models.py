from django.db import models

class Profile(models.Model):
    age = models.PositiveSmallIntegerField()
    number = models.CharField(max_length=15)
    user = models.OneToOneField('account.User', on_delete=models.CASCADE)
