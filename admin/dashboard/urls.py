from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('dashboard/', views.dashboard_view, name='dashboard'),
    path('logout/', views.logout_view, name='logout'),
    path('add/', views.add_post, name='add_post'),
    path('delete/<int:id>/', views.delete_post, name='delete_post'),
    path('update-status/<int:id>/', views.update_status, name='update_status'),
    path('users/', views.manage_users, name='manage_users'),
    path('delete-user/<int:id>/', views.delete_user, name='delete_user'),
    path('schedule/<int:id>/', views.schedule_meeting, name='schedule_meeting'),
    path('meetings/', views.meetings_list, name='meetings_list'),
    path("landingpage/", views.landingpage, name="landingpage"),
    
]