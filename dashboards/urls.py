from django.urls import path
from . import views

urlpatterns = [
    path('',views.dashboard, name='dashboard'),
    path('category/',views.dashboard_category, name='dashboard_category'),
    path('category/delete/<int:category_id>/',views.delete_category, name = "delete_category"),
    path('category/add-category',views.add_category, name='add_category'),
    path('blog/',views.dashboard_blog, name='dashboard_blog'),
    path('blog/delete/<int:blog_id>/',views.delete_blog, name = "delete_blog"),
    path('blog/add-blog',views.add_blog, name='add_blog'),
    path('category/edit-category/<int:category_id>/',views.edit_category, name='edit_category'),
    path('blog/edit-blog/<int:blog_id>/',views.edit_blog, name='edit_blog'),
    path('users/',views.users, name='users'),
    path('users/add-user',views.add_user, name='add_user'),
    path('user/delete/<int:user_id>/',views.delete_user, name = "delete_user"),
    path('user/edit/<int:user_id>/',views.edit_user, name = "edit_user"),
]