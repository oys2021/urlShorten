from rest_framework.generics import GenericAPIView
from rest_framework.response import Response
from rest_framework import status
from django.http import HttpResponseRedirect, Http404
from shortener.services import UrlShortenerService
from .serializers import ShortenUrlSerializer
from shortener.models import ShortURL
from rest_framework import status, filters
from rest_framework.pagination import PageNumberPagination
from rest_framework.mixins import ListModelMixin
from django.http import HttpResponseRedirect, HttpResponseNotFound
from django.shortcuts import redirect
service = UrlShortenerService()

class ShortURLPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100


class ShortURLPagination(PageNumberPagination):
    page_size = 10
    page_size_query_param = "page_size"
    max_page_size = 100



class ShortenUrlView(ListModelMixin, GenericAPIView):
    queryset = ShortURL.objects.all()
    serializer_class = ShortenUrlSerializer
    pagination_class = ShortURLPagination

    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ["long_url", "short_key", "link_type"]
    ordering_fields = ["created_at", "clicks"]
    ordering = ["-created_at"]  

    def get_queryset(self):
        user = self.request.user
        if user.is_authenticated:
            return ShortURL.objects.filter(user=user)
        return ShortURL.objects.none()

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data
        user = request.user if request.user.is_authenticated else None

        url = service.shorten_url(
            user=user,
            long_url=data["long_url"],
            short_key=data.get("short_key"),
            expires_at=data.get("expires_at"),
            link_type=data.get("link_type")
        )

        return Response({
            "short_url": request.build_absolute_uri(f"/{url.short_key}/"),
            "short_key": url.short_key,
            "long_url": url.long_url,
            "expires_at": url.expires_at,
            "link_type": url.link_type
        }, status=status.HTTP_201_CREATED)




class RedirectShortURLView(GenericAPIView):
    authentication_classes = []  
    permission_classes = []       

    def get(self, request, short_key, *args, **kwargs):
        long_url = service.redirect_url(short_key)

        if not long_url:
            return HttpResponseNotFound("<h1>404 – Short URL not found or expired</h1>")

        return redirect(long_url)