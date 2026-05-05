from django.conf import settings
from django.db import models
from django.utils import timezone

class Post(models.Model):
    # 作者（关联到Django自带的用户系统）
    author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    # 标题（限制在200个字符内）
    title = models.CharField(max_length=200)
    # 正文内容（没有长度限制）
    text = models.TextField()
    # 创建时间（默认当前时间）
    created_date = models.DateTimeField(default=timezone.now)
    # 发布时间（允许为空）
    published_date = models.DateTimeField(blank=True, null=True)

    def publish(self):
        self.published_date = timezone.now()
        self.save()

    def __str__(self):
        return self.title
class Comment(models.Model):
    # ForeignKey 建立了评论与文章的连接，related_name 让我们能通过 post.comments 找到所有评论
    post = models.ForeignKey('blog.Post', on_delete=models.CASCADE, related_name='comments')
    author = models.CharField(max_length=200)
    text = models.TextField()
    created_date = models.DateTimeField(default=timezone.now)
    approved_comment = models.BooleanField(default=False)

    def approve(self):
        self.approved_comment = True
        self.save()

    def __str__(self):
        return self.text