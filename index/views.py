from django.shortcuts import render
from index.forms import PostForm


def index(request):
    return render(
        request,
        template_name='index.html',
        context={
            "user": {
                "name": "Liza",
                "password": "safsdfdfgdg"
            }
        }
    )

def about(request):
    return render(request, 'about.html')

def create_post(request):
    form = PostForm()
    return render(
        request,
        template_name='create_post.html',
        context={
            'form': form
        }
    )

