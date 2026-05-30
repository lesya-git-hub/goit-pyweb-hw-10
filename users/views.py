
from .forms import RegisterForm, LoginForm

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout

from .forms import RegisterForm, LoginForm


def signupuser(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect(to='users:login')

    else:
        form = RegisterForm()

    return render(
        request,
        'users/signup.html',
        context={'form': form}
    )


def loginuser(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)

        if form.is_valid():
            user = authenticate(
                request,
                username=form.cleaned_data['username'],
                password=form.cleaned_data['password']
            )

            if user is not None:
                login(request, user)
                return redirect(to='main')

    else:
        form = LoginForm()

    return render(
        request,
        'users/login.html',
        context={'form': form}
    )


def logoutuser(request):
    logout(request)
    return redirect(to='main')
