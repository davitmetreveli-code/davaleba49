from rest_framework import serializers


class SendEmailSerializer(serializers.Serializer):
    subject = serializers.CharField(max_length=255)
    message = serializers.CharField()
    sender_email = serializers.EmailField()
    recipient_email = serializers.EmailField()