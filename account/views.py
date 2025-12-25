from django.shortcuts import render, redirect, reverse
from account.forms import RegistrationForm, LoginForm
from account.models import User


def register(request):
    form = RegistrationForm()
    if request.method == 'POST':
        form = RegistrationForm(request.POST)
        if form.is_valid():
            User.objects.create(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password1']
            )
            return redirect('login')
    return render(request, template_name='account/register.html', context={'form': form})


def login(request):
    form = LoginForm()
    return render(request, template_name='account/login.html', context={'form': form})
