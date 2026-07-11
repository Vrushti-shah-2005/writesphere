from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import login

def register(request):

    if request.method == "POST":

        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # check username already exists
        if User.objects.filter(username=username).exists():

            return render(
                request,
                'register.html',
                {'error': 'Username already exists'}
            )

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        login(request, user)

        return redirect('/')

    return render(
        request,
        'register.html'
    )

from django.contrib.auth import authenticate, login, logout


def user_login(request):

    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:

            login(request, user)
            return redirect('/')

    return render(
        request,
        'login.html'
    )


def user_logout(request):

    logout(request)

    return redirect('/')

