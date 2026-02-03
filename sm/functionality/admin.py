from django.contrib import admin
from .models import Category, Post, Comment
# Register your models here.

class CategoryAdmin(admin.ModelAdmin):
    list_display = ['id', 'name']

class PostAdmin(admin.ModelAdmin):
    list_display = ['id', 'title', 'category', 'username', 'content']

class CommentAdmin(admin.ModelAdmin):
    list_display = ['id', 'comment', 'post', 'user']

admin.site.register(Category, CategoryAdmin)
admin.site.register(Post, PostAdmin)
admin.site.register(Comment, CommentAdmin)

