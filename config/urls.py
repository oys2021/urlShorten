"""
URL configuration for urlShortener project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path,include,re_path
from drf_spectacular.views import SpectacularAPIView, SpectacularRedocView, SpectacularSwaggerView
from shortener.views import RedirectShortURLView, ShortenUrlView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/<str:version>/users/', include('account.urls')),
    path("api/<str:version>/shorten/", include("shortener.urls")),
    # path("api/<str:version>/shorten/<str:short_key>/", RedirectShortURLView.as_view(), name="redirect"),
    re_path(r'^api/(?P<version>[^/]+)/shorten/(?P<short_key>[^/]+)/?$', RedirectShortURLView.as_view()),
    # path("<str:short_key>/", redirect_view, name="redirect-url"),
    path('api/<str:version>/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/<str:version>/schema/swagger-ui/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('api/<str:version>/schema/redoc/', SpectacularRedocView.as_view(url_name='schema'), name='redoc'),
    path('silk/',include('silk.urls',namespace='silk')),
    path('prometheus', include('django_prometheus.urls')),
]


