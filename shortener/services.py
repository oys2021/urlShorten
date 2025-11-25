import string
import secrets
from shortener.models import ShortURL
from django.utils import timezone
from shortener.models import ShortURL

def generate_short_key(length=6):
    characters = string.ascii_letters + string.digits 
    while True:
        key = ''.join(secrets.choice(characters) for _ in range(length))
        if not ShortURL.objects.filter(short_key=key).exists():
            return key

class UrlShortenerService:

    def shorten_url(self,user,long_url,link_type,expires_at=None,short_key=None):

        if short_key:
            if ShortURL.objects.filter(short_key=short_key).exists():
                raise ValueError("This custom alias is already taken.")
        else:
            short_key = generate_short_key()
       
        url = ShortURL.objects.create(
            user=user,
            long_url=long_url,
            short_key=short_key,
            expires_at=expires_at,
            link_type=link_type

        )

        return url


    def redirect_url(self, short_key):

        try:
            url = ShortURL.objects.get(short_key=short_key)
        except ShortURL.DoesNotExist:
            return None  
        
        if url.expires_at and timezone.now() > url.expires_at:
            return None 

        
        url.clicks += 1
        url.save(update_fields=["clicks"])

        return url.long_url



        