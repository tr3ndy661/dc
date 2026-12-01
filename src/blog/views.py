from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Post
from .forms import PostForm

def index(request):
    posts = Post.objects.all()
    return render(request, 'home/index.html', {'posts': posts})

def post_details(request, post_id):
    post_detail = get_object_or_404(Post, id=post_id)
    return render(request, 'home/post_detail.html', {'post_detail': post_detail})

@login_required
def create_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('index')  # Replace 'index' with your actual URL name
    else:
        form = PostForm()
        
    return render(request, 'home/create_post.html', {'form': form})
