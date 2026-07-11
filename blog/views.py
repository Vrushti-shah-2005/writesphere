from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from .models import (
    Post,
    Comment,
    Follow,
    Category,
    Notification
)


def home(request):

    search = request.GET.get('search')

    if search:

        posts = Post.objects.filter(
            title__icontains=search
        )

    else:

        posts = Post.objects.all()

    if request.method == "POST":

        post_id = request.POST.get('post_id')
        text = request.POST.get('text')

        post = Post.objects.get(id=post_id)

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

        return redirect('/')

    return render(
        request,
        'home.html',
        {'posts': posts}
    )

    posts = Post.objects.all()

    if request.method == "POST":

        post_id = request.POST.get('post_id')
        text = request.POST.get('text')

        post = Post.objects.get(id=post_id)

        Comment.objects.create(
            post=post,
            user=request.user,
            text=text
        )

        return redirect('/')

    return render(
        request,
        'home.html',
        {'posts': posts}
    )


def like_post(request, post_id):

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if request.user in post.likes.all():

        post.likes.remove(
            request.user
        )

    else:

        post.likes.add(
            request.user
        )

        if request.user != post.author:

            Notification.objects.create(

                user=post.author,

                message=f"{request.user.username} liked your post '{post.title}'"

            )

    return redirect('/')

    post = get_object_or_404(
        Post,
        id=post_id
    )

    if request.user in post.likes.all():

        post.likes.remove(request.user)

    else:

        post.likes.add(request.user)

    return redirect('/')


def follow_author(request, user_id):

    author = User.objects.get(
        id=user_id
    )

    follow = Follow.objects.filter(
        follower=request.user,
        following=author
    )

    if follow.exists():

        follow.delete()

    else:

        Follow.objects.create(
            follower=request.user,
            following=author
        )

        if request.user != author:

            Notification.objects.create(

                user=author,

                message=f"{request.user.username} started following you"

            )

    return redirect('/')

    author = User.objects.get(
        id=user_id
    )

    follow = Follow.objects.filter(
        follower=request.user,
        following=author
    )

    if follow.exists():

        follow.delete()

    else:

        Follow.objects.create(
            follower=request.user,
            following=author
        )

    return redirect('/')


@login_required
def create_post(request):

    categories = Category.objects.all()

    if request.method == "POST":

        title = request.POST['title']
        content = request.POST['content']
        category_id = request.POST['category']
        image = request.FILES.get('image')

        category = Category.objects.get(
            id=category_id
        )

        Post.objects.create(
    author=request.user,
    title=title,
    content=content,
    category=category,
    image=image
)

        return redirect('/')

    return render(
        request,
        'create_post.html',
        {'categories': categories}
    )
@login_required
def edit_post(request, post_id):

    post = Post.objects.get(id=post_id)

    if request.method == "POST":

        post.title = request.POST['title']
        post.content = request.POST['content']

        category_id = request.POST['category']

        post.category = Category.objects.get(
            id=category_id
        )

        post.save()

        return redirect('/')

    categories = Category.objects.all()

    return render(
        request,
        'edit_post.html',
        {
            'post': post,
            'categories': categories
        }
    )


@login_required
def delete_post(request, post_id):

    post = Post.objects.get(id=post_id)

    post.delete()

    return redirect('/')

@login_required
def profile(request):

    user_posts = Post.objects.filter(
        author=request.user
    )

    total_posts = user_posts.count()

    total_likes = 0

    for post in user_posts:

        total_likes += post.likes.count()

    followers = Follow.objects.filter(
        following=request.user
    ).count()

    following = Follow.objects.filter(
        follower=request.user
    ).count()

    return render(
        request,
        'profile.html',
        {
            'user_posts': user_posts,
            'total_posts': total_posts,
            'total_likes': total_likes,
            'followers': followers,
            'following': following
        }
    )

@login_required
def notifications(request):

    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-created_at')

    return render(
        request,
        'notifications.html',
        {
            'notifications': notifications
        }
    )