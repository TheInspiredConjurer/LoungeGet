"""
URL configuration for LoungeGet_BackEnd project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView

urlpatterns = [
    path("admin/", admin.site.urls),
    path("drf-api-auth/", include("rest_framework.urls")),
    path("loungegetapi/accounts/", include("accounts.urls")),
    path("loungegetapi/airlines/", include("airlines.urls")),
    path("loungegetapi/airports/", include("airport.urls")),
    path("loungegetapi/amenities/", include("amenity.urls")),
    path("loungegetapi/audit_logs/", include("audit_log.urls")),
    path("loungegetapi/blogs/", include("blogs.urls")),
    path("loungegetapi/comments/", include("comment.urls")),
    path("loungegetapi/lounges/", include("lounge.urls")),
    path("loungegetapi/references/", include("reference.urls")),
    path("loungegetapi/reviews/", include("reviews.urls")),
    path("loungegetapi/stats/", include("stats.urls")),
    path("loungegetapi/terminals/", include("terminal.urls")),
    path("loungegetapi/loungeget_admin/", include("loungeget_admin.urls")),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
