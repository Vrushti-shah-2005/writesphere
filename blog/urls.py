from django.urls import path
from . import views

urlpatterns = [

    path(
        '',
        views.home,
        name='home'
    ),

    path(
        'like/<int:post_id>/',
        views.like_post,
        name='like_post'
    ),

    path(
        'follow/<int:user_id>/',
        views.follow_author,
        name='follow_author'
    ),

    path(
        'create-post/',
        views.create_post,
        name='create_post'
    ),

    path(
        'edit/<int:post_id>/',
        views.edit_post,
        name='edit_post'
    ),

    path(
        'delete/<int:post_id>/',
        views.delete_post,
        name='delete_post'
    ),

    path(
        'profile/',
        views.profile,
        name='profile'
    ),

    path(
        'notifications/',
        views.notifications,
        name='notifications'
    ),

]