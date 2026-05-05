from django.contrib import admin
from .models import Post, Comment # 👈 增加 Comment

admin.site.register(Post)
admin.site.register(Comment) # 👈 注册它