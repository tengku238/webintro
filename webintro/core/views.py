from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.contrib.auth.forms import AuthenticationForm
from .forms import RegisterForm, PostForm
from .models import Post

# 1. Landing Page
def home_view(request):
    team_members = ["Evan", "Faris", "Andrea", "Tengku"]  # Contoh data statis
    return render(request, 'core/home.html', {'team_members': team_members})

# 2. Register (PERBAIKAN UTAMA ADA DI SINI)
def register_view(request):
    if request.method == 'POST':
        # Ganti request.data menjadi request.POST
        form = RegisterForm(request.POST) 
        if form.is_valid():
            user = form.save()
            login(request, user) # Auto login
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'core/register.html', {'form': form})

# 3. Login
def login_view(request):
    if request.method == 'POST':
        # AuthenticationForm butuh parameter data=request.POST
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
    else:
        form = AuthenticationForm()
    return render(request, 'core/login.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

# 4. Create Post
@login_required
def create_post_view(request):
    if request.method == 'POST':
        # request.FILES penting untuk upload gambar
        form = PostForm(request.POST, request.FILES) 
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('profile', username=request.user.username)
    else:
        form = PostForm()
    return render(request, 'core/create_post.html', {'form': form})

# 5. Profile Page
def profile_view(request, username):
    profile_user = get_object_or_404(User, username=username)
    posts = Post.objects.filter(user=profile_user).order_by('-created_at')
    return render(request, 'core/profile.html', {
        'profile_user': profile_user, 
        'posts': posts
    })