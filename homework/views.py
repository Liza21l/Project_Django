from django.shortcuts import render, redirect
from account.models import User
from homework.forms import UserRegistrationForm
from homework.models import Profile


# Create your views here.
def register(request):
    form = UserRegistrationForm()
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = User.objects.create(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                password=form.cleaned_data['password1']
            )
            Profile.objects.create(
                age=form.cleaned_data['age'],
                number=form.cleaned_data['number'],
                user=user
            )
            return redirect('login')
    return render(request, template_name='register.html', context={'form': form})
