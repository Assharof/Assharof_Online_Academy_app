from .models import Subscription
from django.shortcuts import redirect, render
from django.shortcuts import redirect
import certifi
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from django.conf import settings
from django.contrib.auth import get_user_model

from rest_framework.decorators import api_view
from rest_framework.response import Response

import requests

from .models import (
    Course,
    Testimonial,
    Teacher,
    Post,
    Enrollment,
    Contact,
    Lesson,
    Subscription,
    DailyClass,
)

from .forms import (
    RegisterForm,
    ContactForm,
    AssignmentForm,
)

from .serializers import CourseSerializer
from .decorators import subscription_required

User = get_user_model()


# HOME
def home(request):
    context = {
        'courses': Course.objects.all(),
        'testimonials': Testimonial.objects.all(),
        'teachers': Teacher.objects.all(),
        'posts': Post.objects.all(),
    }

    return render(request, 'home.html', context)


# REGISTER
def register_view(request):

    form = RegisterForm()

    if request.method == "POST":

        form = RegisterForm(request.POST)

        if form.is_valid():

            user = User.objects.create_user(
                username=form.cleaned_data['email'],
                email=form.cleaned_data['email'],
                first_name=form.cleaned_data['first_name'],
                last_name=form.cleaned_data['last_name'],
                password=form.cleaned_data['password']
            )

            login(request, user)

            return redirect('dashboard')

    return render(request, 'register.html', {'form': form})


# LOGIN
def login_view(request):

    error = None

    if request.method == "POST":

        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user:

            login(request, user)

            return redirect('dashboard')

        else:
            error = "Invalid email or password"

    return render(request, 'login.html', {'error': error})


# LOGOUT
def logout_view(request):

    logout(request)

    return redirect('login')


# CONTACT
def contact_view(request):

    form = ContactForm()

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Message sent successfully"
            )

            return redirect('contact')

    return render(request, 'contact.html', {'form': form})


def contact_success(request):
    return render(request, 'contact_success.html')


# PROFILE
@login_required
def profile_view(request):

    return render(request, 'profile.html')


# DASHBOARD
@login_required
@subscription_required
def dashboard(request):

    daily_classes = DailyClass.objects.all()

    enrollments = Enrollment.objects.filter(
        student=request.user
    )

    return render(
        request,
        'dashboard.html',
        {
            'daily_classes': daily_classes,
            'enrollments': enrollments,
        }
    )


# LESSON DETAIL
@login_required
@subscription_required
def lesson_detail(request, lesson_id):

    lesson = get_object_or_404(
        DailyClass,
        id=lesson_id
    )

    return render(
        request,
        'lesson_detail.html',
        {
            'lesson': lesson
        }
    )


# ENROLL COURSE
@login_required
def enroll_course(request, course_id):

    course = get_object_or_404(
        Course,
        id=course_id
    )

    Enrollment.objects.get_or_create(
        student=request.user,
        course=course
    )

    return redirect('dashboard')


# SUBMIT ASSIGNMENT
@login_required
@subscription_required
def submit_assignment(request, class_id):

    daily_class = get_object_or_404(
        DailyClass,
        id=class_id
    )

    form = AssignmentForm()

    if request.method == 'POST':

        form = AssignmentForm(
            request.POST,
            request.FILES
        )

        if form.is_valid():

            assignment = form.save(commit=False)

            assignment.student = request.user

            assignment.daily_class = daily_class

            assignment.save()

            messages.success(
                request,
                "Assignment submitted"
            )

            return redirect('dashboard')

    return render(
        request,
        'submit_assignment.html',
        {
            'form': form
        }
    )


# PAYSTACK PAYMENT


@login_required
def pay_subscription(request):

    url = "https://api.paystack.co/transaction/initialize"

    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}",
        "Content-Type": "application/json",
    }

    data = {
        "email": request.user.email,
        "amount": 5000 * 100,  # ₦5000 in kobo
        "callback_url": request.build_absolute_uri("/payment/verify/")
    }

    try:
        response = requests.post(
            url,
            json=data,
            headers=headers,
            verify=certifi.where(),
            timeout=20
        )

        res_data = response.json()

        if res_data.get("status"):
            return redirect(res_data["data"]["authorization_url"])

        return redirect("dashboard")

    except requests.exceptions.RequestException:
        return render(request, "payment_error.html")


@login_required
def verify_payment(request):

    reference = request.GET.get("reference")

    url = f"https://api.paystack.co/transaction/verify/{reference}"

    headers = {
        "Authorization": f"Bearer {settings.PAYSTACK_SECRET_KEY}"
    }

    try:
        response = requests.get(
            url,
            headers=headers,
            verify=certifi.where(),
            timeout=20
        )

        res_data = response.json()

        if res_data["data"]["status"] == "success":

            Subscription.objects.update_or_create(
                user=request.user,
                defaults={
                    "active": True,
                    "start_date": timezone.now().date(),
                    "end_date": timezone.now().date() + timezone.timedelta(days=30),
                }
            )

            return redirect("dashboard")

    except requests.exceptions.RequestException:
        pass

    return render(request, "payment_failed.html")

# BLOG DETAIL


def blog_detail(request, id):

    post = get_object_or_404(Post, id=id)

    return render(
        request,
        'blog_detail.html',
        {
            'post': post
        }
    )


# API
@api_view(['GET'])
def course_list_api(request):

    courses = Course.objects.all()

    serializer = CourseSerializer(
        courses,
        many=True
    )

    return Response(serializer.data)


@api_view(['POST'])
def create_course_api(request):

    serializer = CourseSerializer(
        data=request.data
    )

    if serializer.is_valid():

        serializer.save()

        return Response(serializer.data)

    return Response(serializer.errors)
