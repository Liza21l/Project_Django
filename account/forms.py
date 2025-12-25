from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from account.models import User


class RegistrationForm(UserCreationForm):
    class Meta:
        model = User
        fields = ['username', 'email']


class LoginForm(AuthenticationForm):
    pass

