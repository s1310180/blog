from django.http import HttpResponse
from .models import BlogPost

def post_list(request):
    posts = BlogPost.objects.all()
    output = "Blog Posts"
    for post in posts:
        output += f"{post.title}"
    output += ""
    return HttpResponse(output)

def post_detail(request, post_id):
    return HttpResponse(f"Post DetailYou are looking at post ID: {post_id}")

def post_create(request):
    return HttpResponse("Create a New PostSave (Dummy)")