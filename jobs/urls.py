from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('job/<int:pk>/', views.job_detail, name='job_detail'),
    path('job/<int:pk>/apply/', views.apply, name='apply'),
    path('job/<int:pk>/save/', views.save_job, name='save_job'),
    path('job/<int:pk>/unsave/', views.unsave_job, name='unsave_job'),
    path('success/', views.apply_success, name='apply_success'),
    path('saved-jobs/', views.saved_jobs, name='saved_jobs'),
    path('my-applications/', views.my_applications, name='my_applications'),
    path('profile/', views.profile, name='profile'),
    path('notifications/', views.notifications, name='notifications'),
    path('employer/dashboard/', views.employer_dashboard, name='employer_dashboard'),
    path('employer/post-job/', views.post_job, name='post_job'),
    path('employer/job/<int:pk>/applications/', views.job_applications, name='job_applications'),
    path('employer/application/<int:pk>/status/', views.update_status, name='update_status'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
]
