from django.shortcuts import render, redirect, get_object_or_404
from .models import BlogPost
from .forms import BlogPostForm

def post_list(request):
    query = request.GET.get('q', '')
    
    if query:
        posts = BlogPost.objects.filter(title__icontains=query).order_by('-creation_date')
    else:
        posts = BlogPost.objects.all().order_by('-creation_date')

    if request.headers.get('HX-Request'):
        return render(request, 'blog/_post_list.html', {'posts': posts})

    return render(request, 'blog/post_list.html', {'posts': posts})

def post_detail(request, post_id):
    post = get_object_or_404(BlogPost, pk=post_id)
    return render(request, 'blog/post_detail.html', {'post': post})

def post_create(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('post_list')
    else:
        form = BlogPostForm()

    return render(request, 'blog/post_create.html', {'form': form})