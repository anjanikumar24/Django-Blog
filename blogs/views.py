from django.shortcuts import get_object_or_404, render
from .models import Blog,Category
from assignments.models import Social

# Create your views here.
def category_detail(request,id):
    category = get_object_or_404(Category, pk=id)
    posts = Blog.objects.filter(category = category)
    categories = Category.objects.all()
    context = {
        'category': category,
        'posts':posts,
        'categories': categories,
    }
    return render(request,"category.html",context)

def oneblog(request,slug):
    oneblogpost = get_object_or_404(Blog,slug=slug)
    category = oneblogpost.category 
    categories = Category.objects.all()
    socials = Social.objects.all()
    context = {
        'category': category,
        'post':oneblogpost,
        'categories': categories,
        'socials': socials,
    }
    return render(request,"onepageblog.html",context)