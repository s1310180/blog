from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from .models import BlogPost
from .forms import BlogPostForm

def post_list(request):
    posts = BlogPost.objects.all().order_by('-creation_date')

    query = request.GET.get('q', '')
    if query:
        posts = posts.filter(title__icontains=query)

    author_id = request.GET.get('author')
    if author_id:
        posts = posts.filter(author_id=author_id)

    date_val = request.GET.get('date')
    if date_val:
        posts = posts.filter(creation_date__date=date_val)

    if request.headers.get('HX-Request'):
        return render(request, 'blog/_post_list.html', {'posts': posts})

    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, post_id):
    post = get_object_or_404(BlogPost, pk=post_id)
    return render(request, 'blog/post_detail.html', {'post': post})

@login_required
def post_create(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.save()
            return redirect('post_list')
    else:
        form = BlogPostForm()

    return render(request, 'blog/post_create.html', {'form': form})

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'registration/register.html', {'form': form})