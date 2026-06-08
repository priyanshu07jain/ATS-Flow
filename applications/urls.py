from django.urls import path

from .views import (
    ApplicationCreateView,
    MyApplicationsView,
    RecruiterApplicationListView,
    ApplicationStatusUpdateView,
    ApplicationDetailView
)

urlpatterns = [

    path(
        "apply/<slug:slug>/",
        ApplicationCreateView.as_view(),
        name="job-apply"
    ),
    path(
    "my-applications/",
    MyApplicationsView.as_view(),
    name="my-applications"
),
    path(
    "recruiter/",
    RecruiterApplicationListView.as_view(),
    name="recruiter-applications"
),

path(
    "update/<int:pk>/",
    ApplicationStatusUpdateView.as_view(),
    name="application-update"
),
path(
    "<int:pk>/",
    ApplicationDetailView.as_view(),
    name="application-detail"
),

]