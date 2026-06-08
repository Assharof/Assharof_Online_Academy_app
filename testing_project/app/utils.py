from .models import CustomUser
from datetime import date, timedelta
from .models import Subscription
from django.utils import timezone


def has_active_subscription(user):

    sub = Subscription.objects.filter(
        user=user,
        is_active=True
    ).first()

    if not sub:
        return False

    if sub.end_date < timezone.now().date():
        sub.is_active = False
        sub.save()
        return False

    return True


def activate_subscription(user):
    user.is_paid = True
    user.subscription_start = date.today()
    user.subscription_end = date.today() + timedelta(days=30)  # 1 WEEK ACCESS
    user.save()


def expire_subscriptions():
    users = CustomUser.objects.filter(is_paid=True)

    for user in users:
        if user.subscription_end and user.subscription_end < timezone.now().date():
            user.is_paid = False
            user.save()
