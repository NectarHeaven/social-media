from django.shortcuts import render, redirect
from .models import Category, Post, Comment
from django.http import HttpResponse
# Create your views here.

def create_post(request):
    if request.method == 'POST':
        title = request.POST.get('title')
        category_id = request.POST.get('category')
        content = request.FILES.get('content')

        try:
            category = Category.objects.get(id=category_id)
        except Category.DoesNotExist:
            return redirect('create_post')   
        Post.objects.create(
            title=title,
            content=content,
            category=category,
            username=request.user 
        )
        return redirect('home')
    categories = Category.objects.all()
    context = {'categories': categories}
    return render(request, 'create_post.html', context)

def edit_post(request, post_id):
    try:
        post = Post.objects.get(id=post_id, username=request.user)
    except:
        return redirect('home')
    if request.method == 'POST':
        post.title = request.POST.get('title')
        post.category = Category.objects.get(id=request.POST.get('category'))
        post.content = request.FILES.get('content', post.content) 
        post.save()
        return redirect('view_post', post_id=post.id)
    categories = Category.objects.all()
    return render(request, 'edit_post.html', {'post': post, 'categories': categories})


def delete_post(request, post_id):
    if request.user.is_authenticated:
        try:
            post = Post.objects.get(id=post_id, username=request.user)
            post.delete()
        except Post.DoesNotExist:
            return HttpResponse('Something went wrong!!')
    return redirect('home')

def add_comment(request, post_id):
    if request.user.is_authenticated and request.method == 'POST':
        comment_text = request.POST.get('comment')
        try:
            post = Post.objects.get(id=post_id)
            Comment.objects.create(comment=comment_text, post=post, user=request.user)
        except Post.DoesNotExist:
            return HttpResponse('Post does not exist')

    return redirect('home') 


def delete_comment(request, comment_id):
    try:
        comment = Comment.objects.get(id=comment_id, user=request.user)
        post_id = comment.post.id
        comment.delete()
        return redirect('home') 
    except:
        return redirect('home') 


def view_post(request, post_id):
    post = Post.objects.get(id=post_id)
    comments = Comment.objects.filter(post=post)
    context =  {'post': post, 'comments': comments}
    return render(request, 'view_post.html',context)

def dashboard(request):
    if request.user.is_authenticated:
        user_posts = Post.objects.filter(username=request.user)
        context = {'user_posts': user_posts}
        return render(request, 'dashboard.html', context)
    return redirect('login')

