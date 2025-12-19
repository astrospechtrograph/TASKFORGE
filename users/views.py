from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from .forms import CustomRegistrationFrom, CustomAuthForm

def registration_view(request):
    if request.method == "POST":
        form = CustomRegistrationFrom(request.POST)
        print('start')
        if form.is_valid():
            user = form.save()
            print(f"User created: {user.username}, ID: {user.id}, Email: {user.email}")
            login(request, user)
            return redirect('home')
    else:
        form = CustomRegistrationFrom()
        print('form is not valid')
    return render(request, 'users/registration.html', context={'form': form})


def home_view(request):
    user = request.user
    if user:
        context = {
            'user': user
        }
    return render(request, 'users/index.html', context=context)


def logout_view(request):
    user = request.user
    if user:
        logout(request)
    
    return redirect('home')

def login_view(request):
    if request.method == "POST":
        form = CustomAuthForm(request.POST)
        print('post')
        username = request.POST['username']
        password = request.POST['password1']
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect('home')
        else:
            print("неверное имя пользователя")
            
    else:
        form = CustomAuthForm(request.POST)

    return render(request, 'users/login.html', {'form': form})
                