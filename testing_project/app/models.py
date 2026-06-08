from datetime import timedelta
from django.utils import timezone
from django.db import models
from django.contrib.auth.models import AbstractUser
from django.conf import settings

# --------------------
# CUSTOM USER
# --------------------
from datetime import date


class CustomUser(AbstractUser):
    email = models.EmailField(unique=True)
    profile_image = models.ImageField(
        upload_to='profiles/', blank=True, null=True)
    bio = models.TextField(blank=True)

    is_paid = models.BooleanField(default=False)

    # 🔥 NEW: subscription system
    subscription_start = models.DateField(null=True, blank=True)
    subscription_end = models.DateField(null=True, blank=True)

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username']

    def has_active_subscription(self):
        if not self.is_paid:
            return False

        if not self.subscription_end:
            return False

        return self.subscription_end >= date.today()

    def __str__(self):
        return self.email


# --------------------
# PROFILE
# --------------------
class Profile(models.Model):
    user = models.OneToOneField(CustomUser, on_delete=models.CASCADE)
    phone = models.CharField(max_length=20)
    address = models.CharField(max_length=200)
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.user.email


# --------------------
# COURSE
# --------------------
class Course(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='courses/')
    teacher = models.CharField(max_length=200)
    price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# --------------------
# ENROLLMENT
# --------------------
class Enrollment(models.Model):
    student = models.ForeignKey(CustomUser, on_delete=models.CASCADE)
    course = models.ForeignKey(Course, on_delete=models.CASCADE)
    enrolled_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.student.email} - {self.course.title}"


# --------------------
# CONTACT
# --------------------
class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)


# --------------------
# BLOG
# --------------------
class Post(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    image = models.ImageField(upload_to='posts/')
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


# --------------------
# TESTIMONIAL
# --------------------
class Testimonial(models.Model):
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=100)
    message = models.TextField()
    image = models.ImageField(upload_to='testimonials/')
    rating = models.IntegerField(default=5)


# --------------------
# TEACHER
# --------------------
class Teacher(models.Model):
    name = models.CharField(max_length=100)
    qualification = models.CharField(max_length=200)
    bio = models.TextField()
    image = models.ImageField(upload_to='teachers/')


class Lesson(models.Model):

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE,
        related_name='lessons'
    )

    title = models.CharField(max_length=200)

    video = models.FileField(
        upload_to='lessons/videos/',
        blank=True,
        null=True
    )

    content = models.TextField()

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):

        return self.title


class Subscription(models.Model):

    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    active = models.BooleanField(default=False)

    start_date = models.DateField(null=True, blank=True)

    end_date = models.DateField(null=True, blank=True)

    def is_active(self):

        if not self.active:
            return False

        if not self.end_date:
            return False

        return self.end_date >= timezone.now().date()

    def __str__(self):
        return self.user.email


class WeeklyPlan(models.Model):
    title = models.CharField(max_length=200)
    week_number = models.IntegerField()


class DailyClass(models.Model):

    DAYS = (
        ('monday', 'Monday'),
        ('tuesday', 'Tuesday'),
        ('wednesday', 'Wednesday'),
        ('thursday', 'Thursday'),
        ('friday', 'Friday'),
        ('saturday', 'Saturday'),
        ('sunday', 'Sunday'),
    )

    course = models.ForeignKey(
        Course,
        on_delete=models.CASCADE
    )

    title = models.CharField(max_length=200)

    day = models.CharField(
        max_length=20,
        choices=DAYS
    )

    youtube_link = models.URLField()

    document = models.FileField(
        upload_to='documents/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(
        auto_now_add=True
    )

    def __str__(self):
        return self.title


class Assignment(models.Model):

    student = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE
    )

    daily_class = models.ForeignKey(
        DailyClass,
        on_delete=models.CASCADE
    )

    file = models.FileField(
        upload_to='assignments/'
    )

    submitted_at = models.DateTimeField(
        auto_now_add=True
    )

    grade = models.CharField(
        max_length=10,
        blank=True
    )

    feedback = models.TextField(
        blank=True
    )

    def __str__(self):
        return self.student.email
