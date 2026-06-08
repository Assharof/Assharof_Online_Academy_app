from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('accounts/register/', views.register_view, name='register'),
    path('accounts/login/', views.login_view, name='login'),
    path('accounts/logout/', views.logout_view, name='logout'),

    path('contact/', views.contact_view, name='contact'),
    path('contact-success/', views.contact_success, name='contact_success'),

    path('dashboard/', views.dashboard, name='dashboard'),
    path('profile/', views.profile_view, name='profile'),

    path('enroll/<int:course_id>/', views.enroll_course, name='enroll_course'),

    path('blog/<int:id>/', views.blog_detail, name='blog_detail'),

    path(
        'password-reset/',
        auth_views.PasswordResetView.as_view(),
        name='password_reset'
    ),

    path(
        'password-reset/done/',
        auth_views.PasswordResetDoneView.as_view(),
        name='password_reset_done'
    ),

    path(
        'reset/<uidb64>/<token>/',
        auth_views.PasswordResetConfirmView.as_view(),
        name='password_reset_confirm'
    ),

    path(
        'reset/done/',
        auth_views.PasswordResetCompleteView.as_view(),
        name='password_reset_complete'
    ),
    path('api/courses/', views.course_list_api),
    path('api/courses/create/', views.create_course_api),
    path(
        'lesson/<int:lesson_id>/',
        views.lesson_detail,
        name='lesson_detail'
    ),
    path('pay/', views.pay_subscription, name='pay_subscription'),
    path('payment/verify/', views.verify_payment, name='verify_payment'),
]
