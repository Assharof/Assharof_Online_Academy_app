from .models import Subscription
from .models import Lesson
from django.contrib import admin
from .models import Course, Testimonial, Teacher, Post, Contact, Enrollment
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser


@admin.register(Course)
class CourseAdmin(admin.ModelAdmin):
    list_display = ['title', 'teacher', 'price']
    search_fields = ['title']


@admin.register(Testimonial)
class TestimonialAdmin(admin.ModelAdmin):
    list_display = ['name', 'role', 'rating']


@admin.register(Teacher)
class TeacherAdmin(admin.ModelAdmin):
    list_display = ['name', 'qualification']


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'created_at']
    search_fields = ['title']


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'created_at']


@admin.register(Enrollment)
class EnrollmentAdmin(admin.ModelAdmin):
    list_display = ['student', 'course', 'enrolled_at']


@admin.register(CustomUser)
class CustomUserAdmin(UserAdmin):

    list_display = [
        'email',
        'first_name',
        'last_name',
        'is_staff',
    ]

    ordering = ['email']

    fieldsets = UserAdmin.fieldsets + (
        (
            'Extra Fields',
            {
                'fields': (
                    'profile_image',
                    'bio',
                )
            },
        ),
    )


@admin.register(Lesson)
class LessonAdmin(admin.ModelAdmin):

    list_display = [
        'title',
        'course',
        'created_at'
    ]


@admin.register(Subscription)
class SubscriptionAdmin(admin.ModelAdmin):
    list_display = ['user', 'active', 'start_date', 'end_date']
    list_filter = ['active']
