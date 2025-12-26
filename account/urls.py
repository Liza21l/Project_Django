from django.urls import path
from account import views

app_name = 'account'

urlpatterns = [
    path('register/', views.register, name='register'),
    path('login/', views.login, name='login'),
    path('profile/<int:id>/',  views.profile, name='profile'),
    path('profile/<int:id>/subscribe/', views.subscribe, name='subscribe'),
    path('profile/<int:id>/unsubscribe/', views.unsubscribe, name='unsubscribe'),
]

