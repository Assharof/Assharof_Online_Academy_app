from django.shortcuts import redirect
from django.contrib import messages
from .models import Subscription


def subscription_required(view_func):

    def wrapper(request, *args, **kwargs):

        if not request.user.is_authenticated:
            return redirect('login')

        subscription = Subscription.objects.filter(
            user=request.user,
            active=True
        ).first()

        if not subscription:

            messages.error(
                request,
                "You need an active subscription."
            )

            return redirect('pay_subscription')

        if not subscription.is_active():

            messages.error(
                request,
                "Subscription expired."
            )

            return redirect('pay_subscription')

        return view_func(request, *args, **kwargs)

    return wrapper
