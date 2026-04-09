from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.db.models import Case, When, IntegerField, Count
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


# 📊 DASHBOARD (with PRIORITY + FILTER + SORT + CATEGORY COUNTS)
@login_required
def dashboard_view(request):

    posts = Post.objects.annotate(
        priority_rank=Case(
            When(priority='Urgent', then=4),
            When(priority='High',   then=3),
            When(priority='Medium', then=2),
            When(priority='Low',    then=1),
            output_field=IntegerField(),
        )
    ).order_by('-priority_rank', '-created_at')

    # 🔍 FILTER BY STATUS
    status = request.GET.get('status')
    if status:
        posts = posts.filter(status=status)

    # 🗂️ FILTER BY PRIORITY
    priority = request.GET.get('priority')
    if priority:
        posts = posts.filter(priority=priority)

    # 📂 FILTER BY CATEGORY (complaint / accident)
    category = request.GET.get('category')
    if category:
        posts = posts.filter(report_type=category)

    # 📅 SORT BY DATE
    sort = request.GET.get('sort')
    if sort == 'newest':
        posts = posts.order_by('-created_at')
    elif sort == 'oldest':
        posts = posts.order_by('created_at')

    # 📊 COUNTS FOR SUMMARY HERO (always from ALL posts, not filtered)
    all_posts       = Post.objects.all()
    total_count     = all_posts.count()
    complaint_count = all_posts.filter(report_type='complaint').count()
    accident_count  = all_posts.filter(report_type='accident').count()

    def pct(n):
        return round((n / total_count * 100) if total_count else 0)

    return render(request, 'dashboard.html', {
        'posts':            posts,
        'total_count':      total_count,
        'complaint_count':  complaint_count,
        'accident_count':   accident_count,
        'complaint_pct':    pct(complaint_count),
        'accident_pct':     pct(accident_count),
    })


# ➕ ADD POST
@login_required
def add_post(request):
    if request.method == 'POST':
        report_type = request.POST.get('report_type', 'complaint')

        Post.objects.create(
            title=request.POST.get('title', ''),
            content=request.POST.get('content', ''),
            image=request.FILES.get('image'),
            priority=request.POST.get('priority') or 'Low',

            # 📋 Report type fields
            report_type=report_type,
            category=request.POST.get('category') if report_type == 'complaint' else None,
            incident_type=request.POST.get('incident_type') if report_type == 'accident' else None,
            location=request.POST.get('location') if report_type == 'accident' else None,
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
        post.priority = request.POST.get('priority')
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

    status = request.GET.get('status')
    if status:
        posts = posts.filter(status=status)

    q = request.GET.get('q')
    if q:
        posts = posts.filter(title__icontains=q) | posts.filter(content__icontains=q)

    sort = request.GET.get('sort')
    if sort == 'oldest':
        posts = posts.order_by('meeting_date')
    else:
        posts = posts.order_by('-meeting_date')

    total          = posts.count()
    pending_count  = posts.filter(status='Pending').count()
    ongoing_count  = posts.filter(status='Ongoing').count()
    resolved_count = posts.filter(status='Resolved').count()

    def pct(n):
        return round((n / total * 100) if total else 0)

    months = [
        (1, 'January'),  (2, 'February'), (3, 'March'),
        (4, 'April'),    (5, 'May'),       (6, 'June'),
        (7, 'July'),     (8, 'August'),    (9, 'September'),
        (10, 'October'), (11, 'November'), (12, 'December'),
    ]

    return render(request, 'meetings_list.html', {
        'posts':           posts,
        'pending_count':   pending_count,
        'ongoing_count':   ongoing_count,
        'resolved_count':  resolved_count,
        'pending_pct':     pct(pending_count),
        'ongoing_pct':     pct(ongoing_count),
        'resolved_pct':    pct(resolved_count),
        'months':          months,
    })


# 🏠 LANDING PAGE
def landingpage(request):
    return render(request, 'landingpage.html')