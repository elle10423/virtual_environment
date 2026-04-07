from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Case, When, IntegerField
from .models import Post


# 🔐 LOGIN
def login_view(request):
    if request.method == 'POST':
        user = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'login.html', {'error': 'Invalid login credentials'})

    return render(request, 'login.html')


# 🚪 LOGOUT
def logout_view(request):
    logout(request)
    return redirect("landingpage")


# 📊 DASHBOARD (with PRIORITY + FILTER + SORT)
@login_required
def dashboard_view(request):

    # 🔥 PRIORITY RANKING (REAL WORLD FIX)
    posts = Post.objects.annotate(
        priority_rank=Case(
            When(priority='Urgent', then=4),
            When(priority='High', then=3),
            When(priority='Medium', then=2),
            When(priority='Low', then=1),
            output_field=IntegerField(),
        )
    ).order_by('-priority_rank', '-created_at')

    # 🔍 FILTER BY STATUS
    status = request.GET.get('status')
    if status:
        posts = posts.filter(status=status)

    # 📅 SORT BY DATE (optional override)
    sort = request.GET.get('sort')
    if sort == 'newest':
        posts = posts.order_by('-created_at')
    elif sort == 'oldest':
        posts = posts.order_by('created_at')

    return render(request, 'dashboard.html', {'posts': posts})


# ➕ ADD POST (WITH PRIORITY DEFAULT)
@login_required
def add_post(request):
    if request.method == 'POST':
        Post.objects.create(
            title=request.POST['title'],
            content=request.POST['content'],
            image=request.FILES.get('image'),
            priority=request.POST.get('priority') or 'Low'
        )
        return redirect('dashboard')

    return render(request, 'add_post.html')


# ❌ DELETE POST
@login_required
def delete_post(request, id):
    post = get_object_or_404(Post, id=id)
    post.delete()
    return redirect('dashboard')


# 🔄 UPDATE STATUS + PRIORITY
@login_required
def update_status(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':
        post.status = request.POST.get('status')
        post.priority = request.POST.get('priority')  # ✅ PRIORITY ADDED
        post.save()

    return redirect('dashboard')


# 👥 USER MANAGEMENT
@login_required
def manage_users(request):
    users = User.objects.all()
    return render(request, 'manage_users.html', {'users': users})


# ❌ DELETE USER
@login_required
def delete_user(request, id):
    user = get_object_or_404(User, id=id)
    user.delete()
    return redirect('manage_users')


# 📅 SCHEDULE MEETING
@login_required
def schedule_meeting(request, id):
    post = get_object_or_404(Post, id=id)

    if request.method == 'POST':
        post.meeting_date = request.POST.get('date')
        post.meeting_time = request.POST.get('time')
        post.save()
        return redirect('dashboard')

    return render(request, 'schedule_meeting.html', {'post': post})


# 📆 MEETINGS LIST
@login_required
def meetings_list(request):
    posts = Post.objects.exclude(meeting_date=None)

    month = request.GET.get('month')
    if month:
        posts = posts.filter(meeting_date__month=month)

    sort = request.GET.get('sort')
    if sort == 'newest':
        posts = posts.order_by('-meeting_date')
    elif sort == 'oldest':
        posts = posts.order_by('meeting_date')

    return render(request, 'meetings_list.html', {'posts': posts})


# 🏠 LANDING PAGE
def landingpage(request):
    return render(request, 'landingpage.html')