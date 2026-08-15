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
    path("api/accounts/", include("accounts.urls")),
    path("api/airlines/", include("airlines.urls")),
    path("api/airport/", include("airport.urls")),
    path("api/amenity/", include("amenity.urls")),
    path("api/audit_log/", include("audit_log.urls")),
    path("api/blogs/", include("blogs.urls")),
    path("api/comment/", include("comment.urls")),
    path("api/lounge/", include("lounge.urls")),
    path("api/reference/", include("reference.urls")),
    path("api/reviews/", include("reviews.urls")),
    path("api/stats/", include("stats.urls")),
    path("api/terminal/", include("terminal.urls")),
]


if settings.DEBUG:
    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT,
    )
