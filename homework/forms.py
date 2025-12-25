from django import forms

from account.models import User


class UserRegistrationForm(forms.ModelForm):
    password1 = forms.CharField(label='Password', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Confirm Password', widget=forms.PasswordInput)
    age = forms.IntegerField()
    number = forms.CharField(max_length=15)
    class Meta:
        model = User
        fields = ['username', 'email', 'password1', "password2", 'first_name', 'last_name', 'age', 'number']

    def clean_number(self):
        number = self.cleaned_data.get('number')
        if not number.startswith('+380'):
            raise forms.ValidationError("Phone number must been Ukrainian format +380XXXXXXXXX")
        return number

    def clean(self):
        cleaned_data = super().clean()
        password1 = cleaned_data.get("password1")
        password2 = cleaned_data.get("password2")

        if password1 and password2 and password1 != password2:
            self.add_error('password2', "Passwords do not match")

        return cleaned_data