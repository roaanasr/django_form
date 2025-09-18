from django.shortcuts import render
from .models import Blog
from .forms import BlogForm

def blog_view(request):
    blogs = Blog.objects.filter(is_published=True)
    return render(request, 'blogs/home.html', {'blogs': blogs})

def add_blog(request):
    form = BlogForm(request.POST or None)
    if request.POST:
        print(request.POST)
        title = request.POST.get('title')
        description = request.POST.get('description')
        article = request.POST.get('article')
        is_published = request.POST.get('is_published') == 'on'

        Blog.objects.create(
            title=title,
            description=description,
            article=article,
            is_published=is_published
        )

    context = {"form": form}
    return render(request, 'blogs/add.html', context)