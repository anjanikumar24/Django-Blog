from django.shortcuts import render,redirect, get_object_or_404
from blogs.models import Category,Blog
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.text import slugify
from django.contrib.auth.models import User

@login_required(login_url = 'user_login_form')
def dashboard(request):
    category_count = Category.objects.all().count()
    blog_count = Blog.objects.all().count()
    context = {
        'category_count': category_count,
        'blog_count': blog_count
    }
    return render(request,"dashboard/dashboard.html",context)

@login_required(login_url = 'user_login_form')
def dashboard_category(request):
    categories = Category.objects.all()
    context = {
        'categories' : categories
    }
    return render(request,"dashboard/category.html",context)


@login_required(login_url='user_login_form')
def delete_category(request, category_id):
    category = get_object_or_404(Category, id=category_id)
    category.delete()
    return redirect('dashboard_category')


@login_required(login_url='user_login_form')
def add_category(request):
    if request.method == "POST":
        category_name = request.POST.get('category_name')

        if category_name:
            Category.objects.create(category_name=category_name)
            messages.success(request, "Blog added successfully!")
            return redirect('add_category')
        else:
            messages.error(request, "Category name cannot be empty!")

    return render(request, "dashboard/add_category.html")



@login_required(login_url = 'user_login_form')
def dashboard_blog(request):
    blogs = Blog.objects.all()
    context = {
        'blogs' : blogs
    }
    return render(request,"dashboard/blog.html",context)

@login_required(login_url='user_login_form')
def delete_blog(request, blog_id):
    blog = get_object_or_404(Blog, id=blog_id)
    blog.delete()
    return redirect('dashboard_blog')

@login_required(login_url='user_login_form')
def add_blog(request):
    categories = Category.objects.all()
    if request.method == "POST":
        blog_title = request.POST.get("title")
        category_id = request.POST.get('category')
        blog_image = request.FILES.get('image')
        short_description = request.POST.get('short_description')
        blog_body = request.POST.get('body')
        is_featured = request.POST.get('is_featured')
        if not blog_title or not category_id or not blog_image or not short_description or not blog_body or not is_featured:
            messages.error(request, "All fields are required!")
            return redirect('add_blog')
        category = Category.objects.get(id = category_id)
        slug = slugify(blog_title)
        data = Blog(title = blog_title, slug = slug, category = category, author = request.user, featured_image = blog_image, short_description = short_description, blog_body = blog_body, status = 1, is_featured = True if is_featured == "True" else False)
        data.save()
        messages.success(request, "Blog added successfully!")
        return redirect('add_blog')
    context = {
        'categories' : categories
    }
    return render(request, "dashboard/add_blog.html",context)


@login_required(login_url='user_login_form')
def edit_category(request,category_id):
    category = Category.objects.get(id = category_id)
    if request.method == "POST":
        category_name = request.POST.get('category_name')
        if not category_name:
            messages.error(request, "Category name cannot be empty!")
            return redirect('edit_category', category_id=category.id)
        data = Category.objects.get(id = category_id)
        data.category_name = category_name
        data.save()
        messages.success(request, "Category updated successfully!")
        return redirect('edit_category', category_id=category.id)
    context = {
        'category': category
    }
    return render(request,"dashboard/edit_category.html",context)

@login_required(login_url='user_login_form')
def edit_blog(request,blog_id):
    blog = Blog.objects.get(id = blog_id)
    categories = Category.objects.all()
    context = {
        'blog': blog,
        'categories': categories
    }
    if request.method == "POST":
        blog_title = request.POST.get("title")
        category_id = request.POST.get('category')
        blog_image = request.FILES.get('image')
        short_description = request.POST.get('short_description')
        blog_body = request.POST.get('body')
        is_featured = request.POST.get('is_featured')
        if not blog_title or not category_id or not blog_image or not short_description or not blog_body or not is_featured:
            messages.error(request, "All fields are required!")
            return redirect('edit_blog',blog_id = blog.id)
        category = Category.objects.get(id = category_id)
        slug = slugify(blog_title)
        data = Blog.objects.get(id = blog_id)
        data.title = blog_title
        data.slug = slug
        data.category = category
        data.featured_image = blog_image
        data.short_description = short_description
        data.blog_body = blog_body
        data.is_featured = True if is_featured == "True" else False
        data.save()
        messages.success(request, "Blog updated successfully!")
        return redirect('edit_blog', blog_id=blog.id)
    
    return render(request,"dashboard/edit_blog.html",context)

def users(request):
    users = User.objects.all()
    context = {
        'users' : users
    }
    return render(request,'dashboard/users.html',context)


@login_required(login_url='user_login_form')
def add_user(request):
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        is_staff = True if request.POST.get('is_staff') == 'on' else False
        is_superuser = True if request.POST.get('is_superuser') == 'on' else False
        is_active = True if request.POST.get('is_active') == 'True' else False

  
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
            return redirect('add_user')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already exists.")
            return redirect('add_user')
        
        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        user.first_name = first_name
        user.last_name = last_name
        user.is_staff = is_staff
        user.is_superuser = is_superuser
        user.is_active = is_active
        user.save()

        messages.success(request, "User added successfully.")
        return redirect('add_user')

    return render(request, "dashboard/add_user.html")

@login_required(login_url='user_login_form')
def delete_user(request,user_id):
    user = get_object_or_404(User, pk = user_id)
    user.delete()
    return redirect('users')

@login_required(login_url='user_login_form')
def edit_user(request,user_id):
    user_obj = get_object_or_404(User, pk = user_id)
    if request.method == "POST":
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        is_staff = True if request.POST.get('is_staff') == 'on' else False
        is_superuser = True if request.POST.get('is_superuser') == 'on' else False
        is_active = True if request.POST.get('is_active') == 'True' else False

        user_obj.first_name = first_name
        user_obj.last_name = last_name
        user_obj.username = username
        user_obj.email = email
        user_obj.is_staff = is_staff
        user_obj.is_superuser = is_superuser
        user_obj.is_active = is_active
        if password:
            user_obj.set_password(password)
        user_obj.save()
        messages.success(request, "User updated successfully.")
        return redirect('users')
    context = {
        'user_obj': user_obj
    }
    return render(request,"dashboard/edit_user.html",context)