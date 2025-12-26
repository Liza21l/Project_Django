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

def profile(request, id):
    user =  User.objects.get(id = id)
    return render(request, template_name='account/profile.html', context={'user': user})

def subscribe(request, id):
    user =  User.objects.get(id = id)
    request.user.subscribe(user)
    return redirect('account:profile', id = id)
    

def unsubscribe(request, id):
    user =  User.objects.get(id = id)
    request.user.unsubscribe(user)
    return redirect('account:profile', id = id)
