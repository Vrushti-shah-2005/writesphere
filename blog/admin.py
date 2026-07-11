from django.contrib import admin
from .models import Category, Post, Comment, Follow

admin.site.register(Category)
admin.site.register(Post)
admin.site.register(Comment)
admin.site.register(Follow)