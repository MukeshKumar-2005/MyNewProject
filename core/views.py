from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.contrib.auth import authenticate,login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from .forms import SignUpForm
from .models import Post
from .forms import ContactForm
from .models import ContactMessage
from django.db.models import Count
from .models import Categories
from .forms import PostForm
from .forms import ProfileForm
from .models import Profile,UserDetails
from django.contrib.auth.models import User
from .forms import UserDetailsForm, ProfileUpdateForm


User = get_user_model()


def home(request):
    return render(request, 'home.html')

def index(request):
    return render(request, 'index.html')

def about(request):
    return render(request, 'about.html')

def blog(request):
    return render(request,'blog.html')

def contact(request):
    return render(request,'contact.html')

def services(request):
    return render(request,'services.html')

def dashboard_view(request):
   
    return render(request, 'dashboard.html')

def signup_view(request):
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            form.save()  
            messages.success(request, "Account created successfully!")
            return redirect('login')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
           
            if user.is_superuser: 
                return redirect('/admin/')  
            else: 
                return redirect('dashboard')  
        else:
            messages.error(request, "Invalid username or password")
    else:
        form = AuthenticationForm()
    return render(request, 'login.html', {'form': form})


def contact_view(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()  
            messages.success(request, "Your message has been sent successfully!")
            return redirect('contact')  
    else:
        form = ContactForm()
    
    return render(request, 'contact.html', {'form': form})

def dashboard_view(request):
    
    posts = Post.objects.filter(user=request.user).order_by('-created_at')
    
    return render(request, 'home.html', { 
        'posts': posts,
        'current_user': request.user,  
    })



def logout_view(request):
    logout(request)
    return redirect('login')




def home(request):
    User = get_user_model()

    posts = Post.objects.all()
    users = User.objects.annotate(post_count=Count('posts'))

    return render(request, 'home.html', {
        'posts': posts,
        'users': users,
        'current_user': request.user
    })


@login_required
def home(request):
    posts = Post.objects.filter(user=request.user).order_by('-created_at')
    return render(request, 'home.html', {'posts': posts, 'current_user': request.user})

@login_required
def add_post(request):
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES)
        if form.is_valid():
            post = form.save(commit=False)
            post.user = request.user
            post.save()
            return redirect('home')
    else:
        form = PostForm()
    return render(request, 'add_edit_post.html', {'form': form, 'title': 'Add Post'})

@login_required
def edit_post(request, id):
    post = get_object_or_404(Post, id=id, user=request.user)
    if request.method == 'POST':
        form = PostForm(request.POST, request.FILES, instance=post)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = PostForm(instance=post)
    return render(request, 'add_edit_post.html', {'form': form, 'title': 'Edit Post'})

@login_required
def delete_post(request, id):
    post = get_object_or_404(Post, id=id, user=request.user)
    post.delete()
    return redirect('home')

# Used for show the post in blog page
def blog(request):
    posts = Post.objects.all().order_by('-created_at') 
    return render(request, 'blog.html', {'posts': posts})

# This route is used for showing categories on services page
def services(request):
    categories = Categories.objects.filter(status= True)
    return render(request, 'services.html', {'categories': categories})

# This route is used for showing categories on home page
def home(request):
    categories = Categories.objects.filter(status=True)  # used for fetching all categories
    context = {'categories': categories}
    return render(request, 'index.html', context)



"""
def update_profile(request, user_id):
    user = get_object_or_404(User, id=user_id)
    profile = get_object_or_404(Profile, user=user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            return redirect('dashboard') 
    else:
        form = ProfileForm(instance=profile)

    return render(request, 'update_profile.html', {'form': form})

"""

@login_required
def update_profile(request, user_id):
  
    if request.user.id != user_id:
        return redirect('dashboard')  

    user = get_object_or_404(User, id=user_id)

    
    details, created = UserDetails.objects.get_or_create(user=user)
    profile, created = Profile.objects.get_or_create(user=user)

    if request.method == 'POST':
        user_form = UserDetailsForm(request.POST, instance=details)
        profile_form = ProfileUpdateForm(request.POST, request.FILES, instance=profile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            return redirect('dashboard')  
    else:
        user_form = UserDetailsForm(instance=details)
        profile_form = ProfileUpdateForm(instance=profile)

    context = {
        'user_form': user_form,
        'profile_form': profile_form,
    }
    return render(request, 'update_profile.html', context)