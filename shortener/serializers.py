from shortener.models import ShortURL
from rest_framework import serializers

class ShortenUrlSerializer(serializers.Serializer):
    long_url = serializers.URLField()
    short_key = serializers.CharField(required=False, allow_null=True, allow_blank=True)
    expires_at = serializers.DateTimeField(required=False, allow_null=True)
    link_type = serializers.CharField()
    short_url = serializers.SerializerMethodField()  

    def get_short_url(self, obj):
        request = self.context.get('request')
        if request:
            return request.build_absolute_uri(f"/api/v1/shorten/{obj.short_key}/")
        return f"http://127.0.0.1:8000/api/v1/shorten/{obj.short_key}/"

    def validate_short_key(self, value):
        if value and ShortURL.objects.filter(short_key=value).exists():
            raise serializers.ValidationError("This custom alias already exists.")
        return value




    
