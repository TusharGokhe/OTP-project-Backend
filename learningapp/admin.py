from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import User_signup,otp_verify
# Register your models here.

admin.site.register(User_signup)
admin.site.register(otp_verify)
