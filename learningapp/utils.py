import random

from django.utils import timezone
from datetime import timedelta
from .models import otp_verify
from django.core.mail import send_mail
from django.conf import settings

def generate_otp():
    return str(random.randint(100000,999999))
def create_otp(user):
    otp_code=generate_otp()
    expiry=timezone.now()+timedelta(minutes=5)
    otp_obj=otp_verify.objects.create(user=user,otp=otp_code,valid_untill=expiry)
    return otp_code
def send_otp_email(user,otp_code):
    subject="your otp code is "
    massage=f"tour otp is {otp_code}"
    email_from=settings.EMAIL_HOST_USER
    recipient_list=[user.email]
    send_mail(subject,massage,email_from,recipient_list)

