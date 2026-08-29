from django.shortcuts import render

from django.urls import reverse
from paypal.standard.forms import PayPalPaymentsForm
from django.conf import settings
import uuid

from . models import Donation

import stripe


# - Checkout page 

def my_donation(request):

    # PayPal functionality


    # Get the current host of the requested website

    host = request.get_host()


    # Get the item from the Donation model

    donation = Donation.objects.get(id=1)


    # PayPal dictionary 

    paypal_dict = {

        'business': settings.PAYPAL_RECEIVER_EMAIL,

        'amount': donation.amount,

        'item_name': donation.title,

        'no_shipping': '2',

        'invoice': str(uuid.uuid4()),

        'currency_code': 'USD',

        'notify_url': 'http://{}{}'.format(host, reverse("paypal-ipn")),

        'return_url': 'http://{}{}'.format(host, reverse("payment-success")),

        'cancel_return': 'http://{}{}'.format(host, reverse("payment-failed")),

    }


    paypal_form = PayPalPaymentsForm(initial=paypal_dict)


    # Stripe functionality

    
    '''
    stripe.api_key = settings.STRIPE_PRIVATE_KEY

    session = stripe.checkout.Session.create(
    line_items=[{

      'price': 'price_1NJf9qIwkDjL5wroiZ0dl0TV', # Enter your API ID here
        
      'quantity': 1,
  
    }],

    mode='payment',
  
    success_url=request.build_absolute_uri(reverse('payment-success')) + '?session_id={CHECKOUT_SESSION_ID}',
  
    cancel_url=request.build_absolute_uri(reverse('payment-failed'))
  
  )
  '''
  
    return render(request, 'donation/my-donation.html', {'paypal_form': paypal_form}) # Remeber to pass in your Stripe parameters (Check out the relevant video lectures)


# - Payment success

def payment_success(request):

    #import time

    #time.sleep(10)

    return render(request, 'donation/payment-success.html')


# - Payment failed 

def payment_failed(request):

    return render(request, 'donation/payment-failed.html')

