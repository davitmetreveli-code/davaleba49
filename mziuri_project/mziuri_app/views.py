from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.core.mail import send_mail

from .serializers import SendEmailSerializer


class SendEmailAPIView(APIView):

    def post(self, request):
        serializer = SendEmailSerializer(data=request.data)

        if serializer.is_valid():
            subject = serializer.validated_data['subject']
            message = serializer.validated_data['message']
            sender_email = 'iamwantedguy@gmail.com'

            send_mail(
                subject,
                message,
                sender_email,
                ['giokhomaa@gmail.com'],
                fail_silently=False,
            )

            return Response({"detail": "Email sent successfully!"})

        return Response({"error": "Invalid data"}, status=status.HTTP_400_BAD_REQUEST)