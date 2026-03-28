from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User_signup,otp_verify
from .serializers import UserSignupSerializers
from .utils import create_otp,send_otp_email
from django.utils import timezone 



class UserView(APIView):
    def get(self,request):
        user_data=User_signup.objects.all()
        serializer=UserSignupSerializers(user_data,many=True)
        return Response(serializer.data,status=status.HTTP_200_OK)
    def post(self,request):
        serializer=UserSignupSerializers(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data,status=status.HTTP_201_CREATED)
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
    
class Sendotpview(APIView):
   def post(self,request):
        email=request.data.get("email")
        if not email:
            return Response({"error":"Email is required"},status=status.HTTP_400_BAD_REQUEST)
        user,created=User_signup.objects.get_or_create(email=email)
        otp=create_otp(user)
        send_otp_email(user,otp)
        otp_verify.objects.create(user=user,otp=otp)
        return Response({"message":"otp send successfuly","email":email},status=status.HTTP_200_OK)

# class Verifyotp(APIView):
#     def post(self,request):
#         email=request.data.get("email")
#         otp=request.data.get("otp")
#         try:
#             user=User_signup.objects.get(email=email)
#             otp_obj=otp_verify.objects.filter(user=user,otp=otp).latest("created_at")
#             if otp_obj.is_valid():
#                 return Response({"massage":"verify"},status=status.HTTP_200_OK)
#             else:
#                 return Response({"massage":"otp expired"},status=status.HTTP_400_BAD_REQUEST)
#         except User_signup.DoesNotExist:
#                 return Response({"error":"email not found"},status=status.HTTP_400_BAD_REQUEST)
#         except otp_obj.DoesNotExist:
#                 return Response({"error":"otp not found"},status=status.HTTP_400_BAD_REQUEST)


class Verifyotp(APIView):
    def post(self, request):
        email = request.data.get('email')
        otp = request.data.get('otp')

        if not email or not otp:
            return Response({"error": "Email and OTP are required."}, status=400)

        # Step 2: Find user
        try:
            user = User_signup.objects.get(email=email)
        except User_signup.DoesNotExist:
            return Response({"error": "User not found."}, status=404)

        # Step 3: Fetch latest OTP
        otp_entry = otp_verify.objects.filter(user=user).order_by('-created_at').first()
        if not otp_entry:
            return Response({"error": "No OTP found for this user."}, status=404)

        # Step 4: Check expiry
        if timezone.now() > otp_entry.valid_untill:
            return Response({"error": "OTP expired."}, status=400)

        # Step 5: Validate OTP
        if str(otp_entry.otp).strip() != str(otp).strip():
            return Response({"error": "Invalid OTP."}, status=400)

        otp_entry.delete()

        return Response({"message": "OTP verified successfully!"}, status=200)
