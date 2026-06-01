from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from .forms import RegisterForm, ProfileForm, FoodForm
from .models import Profile, FoodEntry
from django.contrib.auth.decorators import login_required


def register_view(request):
    form = RegisterForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            user = User.objects.create_user(
                username=form.cleaned_data['username'],
                email=form.cleaned_data['email'],
                password=form.cleaned_data['password']
            )
            return redirect('login')

    return render(request, 'register.html', {'form': form})


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user:
            login(request, user)
            return redirect('profile')

    return render(request, 'login.html')


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def dashboard(request):
    profile = Profile.objects.get(user=request.user)
    foods = FoodEntry.objects.filter(user=request.user, date__day=profile.user.date_joined.day)

    consumed = sum(food.calories for food in foods)
    required = profile.bmr()

    return render(request, 'dashboard.html', {
        'profile': profile,
        'consumed': consumed,
        'required': required,
        'foods': foods
    })


@login_required
def profile_view(request):
    form = ProfileForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            profile = form.save(commit=False)
            profile.user = request.user
            profile.save()
            return redirect('dashboard')

    return render(request, 'profile.html', {'form': form})


@login_required
def add_food(request):
    form = FoodForm(request.POST or None)

    if request.method == "POST":
        if form.is_valid():
            food = form.save(commit=False)
            food.user = request.user
            food.save()
            return redirect('dashboard')

    return render(request, 'add_food.html', {'form': form})