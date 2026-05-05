from django.shortcuts import render, get_object_or_404 # 👈 记得导入 get_object_or_404
from django.utils import timezone
from .models import Post
from django.shortcuts import render, get_object_or_404, redirect # 新增 redirect
from .forms import PostForm # 新增引入刚刚写的表单模具
from django.contrib.auth.decorators import login_required
from .forms import PostForm, CommentForm

def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('-published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})

# 👇 下面是新加的详情页服务员
def post_detail(request, pk):
    post = get_object_or_404(Post, pk=pk) # 根据 pk 号码去数据库里找那篇文章，找不到就报 404 错误
    return render(request, 'blog/post_detail.html', {'post': post})
@login_required #
def post_new(request):
    if request.method == "POST":
        # 如果用户点击了“保存”提交了数据
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            # post.published_date = timezone.now()
            post.save() # 正式存入数据库
            return redirect('post_detail', pk=post.pk) # 存完后跳转到刚写好的文章详情页
    else:
        # 如果用户只是刚点进这个页面，给他一张空表单
        form = PostForm()
    return render(request, 'blog/post_edit.html', {'form': form})
@login_required
def post_edit(request, pk):
    # 先把你要修改的那篇文章从数据库拿出来
    post = get_object_or_404(Post, pk=pk)
    
    if request.method == "POST":
        # 如果你修改完点击了保存，用 instance=post 告诉 Django：更新这篇旧文章，而不是新建
        form = PostForm(request.POST, instance=post)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            # post.published_date = timezone.now()
            post.save()
            return redirect('post_detail', pk=post.pk)
    else:
        # 如果你只是刚点进“编辑”按钮，给你一张写满旧内容的表单
        form = PostForm(instance=post)
        
    return render(request, 'blog/post_edit.html', {'form': form})
def add_comment_to_post(request, pk):
    post = get_object_or_404(Post, pk=pk)
    if request.method == "POST":
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.save()
            return redirect('post_detail', pk=post.pk)
    else:
        form = CommentForm()
    return render(request, 'blog/add_comment_to_post.html', {'form': form})
@login_required
def comment_approve(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    comment.approve() # 调用我们在 models 里写的那个 approve 方法
    return redirect('post_detail', pk=comment.post.pk)

@login_required
def comment_remove(request, pk):
    comment = get_object_or_404(Comment, pk=pk)
    post_pk = comment.post.pk
    comment.delete() # 直接从数据库抹掉
    return redirect('post_detail', pk=post_pk)

@login_required
def post_remove(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.delete() # 这行代码会直接从数据库抹掉这篇文章
    return redirect('post_list') # 删完后跳回主页

@login_required
def post_draft_list(request):
    # 过滤出 published_date 为空的文章，按创建时间排序
    posts = Post.objects.filter(published_date__isnull=True).order_by('created_date')
    return render(request, 'blog/post_draft_list.html', {'posts': posts})

@login_required
def post_publish(request, pk):
    post = get_object_or_404(Post, pk=pk)
    post.publish() # 执行模型里的 publish 方法，填入当前时间并保存
    return redirect('post_detail', pk=pk) # 发布成功后，刷新并留在当前详情页