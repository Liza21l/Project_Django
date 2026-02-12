from django.urls import path
from django.contrib.auth.decorators import login_required
from . import views

urlpatterns = [
    path('', views.PostsListView.as_view(), name="post-list"),
    path('home/', views.PostsListView.as_view()),
    path('posts/create/', views.PostCreateView.as_view()),
    path('posts/<int:pk>/', views.PostDetailView.as_view(), name="post-detail"),  # primary_key <-> pk
]