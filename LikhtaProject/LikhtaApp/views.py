from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from .models import Post,Comment
from django.contrib.auth.views import redirect_to_login
from .forms import PostForm, UserForm ,CommentForm
from django.shortcuts import get_object_or_404, redirect
from django.contrib.auth import login
from django.db.models import Count

# Create your views here.

def home (request):
    post = Post.objects.all().annotate(comment_count=Count("comments", distinct=True)).order_by("-created_at")
    return render(request,'home.html',{'post':post})

def PostDetail(request, Post_id):
    detail = get_object_or_404(Post,pk=Post_id)
    comments = detail.comments.all().order_by('-created_at')
    form = CommentForm()
    return render(request,'posts/Post_Detail.html',{'detail':detail, 'form':form, 'comments':comments})

@login_required
def PostCreate(request):
    if request.method == 'POST':
        form = PostForm(request.POST)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'posts/Post_Create.html',{'form':form})

@login_required
def PostEdit(request, Post_id):
    post = get_object_or_404(Post, pk = Post_id, user = request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance = post)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm( instance = post, )
    return render(request, 'posts/Post_Create.html',{'form':form})

@login_required
def PostDelete(request, Post_id):
    post = get_object_or_404(Post, pk = Post_id, user = request.user)
    if request.method == 'POST':
        post.delete()
        return redirect('home')
    return render(request, 'posts/Post_Delete.html',{'post':post})

def register(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password1'])
            user.save()
            login(request, user)
            return redirect('home')
    else:
        form = UserForm()
    return render(request,'registration/register.html',{'form':form})

@login_required
def like_post(request, Post_id):
    post = get_object_or_404(Post,id=Post_id) 
    if post.likes.filter(id=request.user.id).exists():
        post.likes.remove(request.user)
    else :
        post.likes.add(request.user)
    return redirect(request.META.get('HTTP_REFERER','PostDetail'))


@login_required
def comment(request, Post_id):
    post = get_object_or_404(Post, id = Post_id)
    if not request.user.is_authenticated:
        return redirect_to_login(comment.get_absolute_url())
    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            comment = form.save(commit=False)
            comment.post = post
            comment.user = request.user
            comment.save()
    else:
        form = CommentForm( instance = post, )
    return redirect(request.META.get('HTTP_REFERER','PostDetail'))

@login_required
def comment_delete(request, Post_id):
    comment = get_object_or_404(Comment, id = Post_id)
    if not request.user.is_authenticated:
        return redirect_to_login(comment.get_absolute_url())
    if request.method == 'POST': 
        comment.delete()  
    else:
        form = CommentForm( instance = comment )
    return redirect(request.META.get('HTTP_REFERER','PostDetail'))


@login_required
def comment_like(request, Post_id):
    comment = get_object_or_404(Comment,id=Post_id)
    if comment.likes.filter(id=request.user.id).exists():
        comment.likes.remove(request.user)
    else :
        comment.likes.add(request.user)
    return redirect(request.META.get('HTTP_REFERER','PostDetail'))