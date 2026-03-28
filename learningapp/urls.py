from django.urls import path
from .views import UserView,Sendotpview,Verifyotp
urlpatterns = [
    path('user',UserView.as_view()),
    path("sendotp/",Sendotpview.as_view()),
    path("verify/",Verifyotp.as_view(), name='verify'),
    # path('verify', Verifyotp.as_view())   # missing /



]