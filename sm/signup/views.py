from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from functionality.models import Post
# Create your views here.

def sign_up(request):
    context = {}
    if request.method == "POST":
        un = request.POST.get('un')
        em = request.POST.get('em')
        pw1 = request.POST.get('pw1')
        pw2 = request.POST.get('pw2')
        if pw1 != pw2:
            context['error'] = 'Password does not match confirm password'
        else:
            try:
                User.objects.get(username=un)
                context['error'] = 'Username already exists'
            except User.DoesNotExist:
                User.objects.create_user(
                    username=un,
                    email=em,
                    password=pw1,
                )
                return redirect('log_in')
    return render(request, 'sign_up.html', context)

def log_in(request):
    context = {}
    if request.method == "POST":
        un = request.POST.get('un')
        pwd = request.POST.get('pwd')
        user = authenticate(request, username=un, password=pwd)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            context['error'] = 'Incorrect Credentials'
    return render(request, 'log_in.html', context)

def log_out(request):
    logout(request)
    return redirect('log_in')

def home(request):
    if request.user.is_authenticated:
        posts = Post.objects.all().order_by('-id') 
        context = {'posts': posts}
        return render(request, 'home.html', context)
    else:
        return redirect('login')

