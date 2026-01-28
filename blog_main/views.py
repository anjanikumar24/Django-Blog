from django.shortcuts import render,redirect
from blogs.models import Category, Blog
from assignments.models import About, Social
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login, logout


def home(request):
    categories = Category.objects.all()
    feature_blog = Blog.objects.filter(is_featured = True).order_by('-updated_at')
    post_blog = Blog.objects.filter(is_featured = False,status = 1).order_by('-updated_at')
    socials = Social.objects.all()
    try:
        abouts = About.objects.get()
    except:
        abouts = None
    context = {
        'categories': categories,
        'feature_blog' : feature_blog,
        'post_blog' : post_blog,
        'abouts': abouts,
        'socials': socials,
    }
    return render(request,'home.html', context)

def user_register(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        if User.objects.filter(email=email).exists():
            messages.success(request, "Email Already Exit")
            return redirect('user_register_form')
        User.objects.create_user(username = username,email=email,password=password)

        messages.success(request, "Account created successfully")
        return redirect('user_login_form')
    return render(request,"register.html")

def user_login(request):
    if request.method == "POST":
        email = request.POST.get('email')
        password = request.POST.get('password')
        try:
            user_obj = User.objects.get(email=email)
            username = user_obj.username
            user = authenticate(request, username=username, password=password)
        except User.DoesNotExist:
            user = None   
        if user is not None:
            login(request, user)
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid Email or Password")

    return render(request,"login.html")

def user_logout(request): 
    logout(request)
    return redirect('home')