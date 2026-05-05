from django import forms
from .models import Post
from .models import Comment # 

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ('title', 'text',) # 我们只让用户在网页上填标题和正文


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('author', 'text',)