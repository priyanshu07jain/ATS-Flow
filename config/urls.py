from django.contrib import admin
from django.urls import path, include

from accounts.views import HomeView
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path("admin/", admin.site.urls),

    path(
        "",
        HomeView.as_view(),
        name="home"
    ),

    path("accounts/", include("accounts.urls")),
    path("companies/", include("companies.urls")),
    path("jobs/", include("jobs.urls")),
    path(
    "applications/",
    include("applications.urls")
),
    path(
    "candidates/",
    include(
        "candidates.urls"
    )
),
    path(
    "interviews/",
    include(
        "interviews.urls"
    )
),
]

if settings.DEBUG:

    urlpatterns += static(
        settings.MEDIA_URL,
        document_root=settings.MEDIA_ROOT
    )