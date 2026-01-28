from django.contrib import admin
from .models import Category,Blog

class BlogAdmin(admin.ModelAdmin):
    prepopulated_fields = {'slug':('title',)}
    list_display = ('title','created_at','author','category')

admin.site.register(Category)
admin.site.register(Blog,BlogAdmin)