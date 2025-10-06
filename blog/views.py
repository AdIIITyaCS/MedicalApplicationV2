from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils.text import slugify
from django.contrib import messages
from django.http import HttpResponseForbidden

from .models import Post, Category
from .forms import PostForm

# List all published posts
def post_list(request):
    # Get all categories for the sidebar
    categories = Category.objects.all()
    # Get all published posts
    posts = Post.objects.filter(is_draft=False)
    
    return render(request, 'blog/post_list.html', {
        'posts': posts, 
        'categories': categories
    })

# List posts by category
def category_posts(request, slug):
    # Get category or 404
    category = get_object_or_404(Category, slug=slug)
    # Get all published posts in this category
    posts = category.posts.filter(is_draft=False)
    # Get all categories for the sidebar
    categories = Category.objects.all()
    
    return render(request, 'blog/category_posts.html', {
        'category': category, 
        'posts': posts, 
        'categories': categories
    })

# Post detail view
def post_detail(request, slug):
    # Get the post or 404, allow draft to be seen by its author
    post = get_object_or_404(Post, slug=slug)
    # If it's a draft, only allow the author to view it
    if post.is_draft and (not request.user.is_authenticated or post.author != request.user):
        return HttpResponseForbidden("This draft post is not available for viewing.")
    # Get all categories for the sidebar
    categories = Category.objects.all()
    
    return render(request, 'blog/post_detail.html', {
        'post': post, 
        'categories': categories
    })

# Doctor's posts management
@login_required
def my_posts(request):
    # Check if user is doctor
    if request.user.user_type != 'doctor':
        return HttpResponseForbidden("Only doctors can access this page")
    
    # Get all posts by the current user
    posts = Post.objects.filter(author=request.user)
    
    return render(request, 'blog/my_posts.html', {
        'posts': posts
    })

# Helper function to create unique slugs
def get_unique_slug(title, post_id=None):
    from django.utils.text import slugify
    base_slug = slugify(title)
    slug = base_slug
    counter = 1
    
    from .models import Post
    # If editing an existing post, exclude it from the uniqueness check
    query_set = Post.objects.exclude(pk=post_id) if post_id else Post.objects.all()
    
    while query_set.filter(slug=slug).exists():
        slug = f"{base_slug}-{counter}"
        counter += 1
    
    return slug

# Create a new post
@login_required
def post_create(request):
    # Check if user is doctor
    if request.user.user_type != 'doctor':
        return HttpResponseForbidden("Only doctors can create posts")
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.slug = get_unique_slug(post.title)
            post.save()
            messages.success(request, "Post created successfully")
            return redirect('blog:my_posts')
    else:
        form = PostForm()
    
    return render(request, 'blog/post_form.html', {
        'form': form,
        'title': 'Create New Blog Post'
    })

# Edit a post
@login_required
def post_edit(request, slug):
    # Get the post or 404
    post = get_object_or_404(Post, slug=slug)
    
    # Check if user is the author
    if post.author != request.user:
        return HttpResponseForbidden("You can only edit your own posts")
    
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.slug = get_unique_slug(post.title, post.id)
            post.save()
            messages.success(request, "Post updated successfully")
            return redirect('blog:my_posts')
    else:
        form = PostForm(instance=post)
    
    return render(request, 'blog/post_form.html', {
        'form': form,
        'title': 'Edit Blog Post'
    })
